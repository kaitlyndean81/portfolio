from datetime import date

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models.analytics import Analytics
from app.schemas.analytics import AnalyticsCreate


def create_analytics(
    db: Session,
    analytics_data: AnalyticsCreate,
) -> Analytics:
    analytics = Analytics(**analytics_data.model_dump())

    try:
        db.add(analytics)
        db.commit()
        db.refresh(analytics)
    except Exception:
        db.rollback()
        raise

    return analytics


def get_analytics(
    db: Session,
    analytics_id: int,
) -> Analytics | None:
    return db.get(Analytics, analytics_id)


def get_analytics_records(
    db: Session,
    article_id: int | None = None,
    start_date: date | None = None,
    end_date: date | None = None,
    skip: int = 0,
    limit: int = 100,
) -> list[Analytics]:
    statement = select(Analytics)

    if article_id is not None:
        statement = statement.where(Analytics.article_id == article_id)

    if start_date is not None:
        statement = statement.where(
            Analytics.recorded_date >= start_date
        )

    if end_date is not None:
        statement = statement.where(
            Analytics.recorded_date <= end_date
        )

    statement = (
        statement
        .order_by(
            Analytics.recorded_date.desc(),
            Analytics.id.desc(),
        )
        .offset(skip)
        .limit(limit)
    )

    return list(db.scalars(statement).all())


def get_total_page_views(
    db: Session,
    article_id: int | None = None,
) -> int:
    statement = select(func.coalesce(func.sum(Analytics.page_views), 0))

    if article_id is not None:
        statement = statement.where(Analytics.article_id == article_id)

    return db.scalar(statement) or 0


def get_total_unique_visitors(
    db: Session,
    article_id: int | None = None,
) -> int:
    statement = select(
        func.coalesce(func.sum(Analytics.unique_visitors), 0)
    )

    if article_id is not None:
        statement = statement.where(Analytics.article_id == article_id)

    return db.scalar(statement) or 0
