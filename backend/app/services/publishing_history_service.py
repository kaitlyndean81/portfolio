
from datetime import UTC, datetime

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.article import Article
from app.models.publishing_history import PublishingHistory
from app.schemas.publishing_history import PublishingHistoryCreate


def _normalize_utc(history: PublishingHistory) -> PublishingHistory:
    if (
    history.published_at is not None
    and history.published_at.tzinfo is None
):
        history.published_at = history.published_at.replace(tzinfo=UTC)

    if history.created_at.tzinfo is None:
        history.created_at = history.created_at.replace(tzinfo=UTC)

    return history


def create_publishing_history(
    db: Session,
    history_data: PublishingHistoryCreate,
    published_at: datetime | None = None,
) -> PublishingHistory:
    article = db.get(Article, history_data.article_id)

    if article is None:
        raise ValueError("Article does not exist.")

    history = PublishingHistory(
        **history_data.model_dump(),
        published_at=published_at,
    )

    try:
        db.add(history)
        db.commit()
        db.refresh(history)
    except Exception:
        db.rollback()
        raise

    return _normalize_utc(history)


def get_publishing_history(
    db: Session,
    history_id: int,
) -> PublishingHistory | None:
    history = db.get(PublishingHistory, history_id)

    if history is None:
        return None

    return _normalize_utc(history)


def get_article_publishing_history(
    db: Session,
    article_id: int,
    skip: int = 0,
    limit: int = 100,
) -> list[PublishingHistory]:
    statement = (
        select(PublishingHistory)
        .where(PublishingHistory.article_id == article_id)
        .order_by(
            PublishingHistory.created_at.desc(),
            PublishingHistory.id.desc(),
        )
        .offset(skip)
        .limit(limit)
    )

    histories = list(db.scalars(statement).all())

    return [_normalize_utc(history) for history in histories]


def get_all_publishing_history(
    db: Session,
    skip: int = 0,
    limit: int = 100,
) -> list[PublishingHistory]:
    statement = (
        select(PublishingHistory)
        .order_by(
            PublishingHistory.created_at.desc(),
            PublishingHistory.id.desc(),
        )
        .offset(skip)
        .limit(limit)
    )

    histories = list(db.scalars(statement).all())

    return [_normalize_utc(history) for history in histories]
