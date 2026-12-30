
from datetime import UTC, datetime

import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool

import app.models  # noqa: F401
from app.database.connection import Base
from app.models.article import Article
from app.schemas.publishing_history import PublishingHistoryCreate
from app.services import publishing_history_service


@pytest.fixture
def db_session():
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )

    Base.metadata.create_all(engine)

    with Session(engine) as session:
        yield session

    Base.metadata.drop_all(engine)
    engine.dispose()


def create_test_article(db_session: Session) -> Article:
    article = Article(
        title="Test article",
        content="Test article content",
    )

    db_session.add(article)
    db_session.commit()
    db_session.refresh(article)

    return article


def create_test_history(
    db_session: Session,
    article_id: int,
    status: str = "published",
    destination: str = "GitHub Pages",
):
    history_data = PublishingHistoryCreate(
        article_id=article_id,
        status=status,
        destination=destination,
    )

    return publishing_history_service.create_publishing_history(
        db_session,
        history_data,
    )


def test_create_publishing_history(db_session: Session):
    article = create_test_article(db_session)

    published_at = datetime(2026, 12, 29, 12, 0, tzinfo=UTC)

    history_data = PublishingHistoryCreate(
        article_id=article.id,
        status="published",
        destination="GitHub Pages",
    )

    history = publishing_history_service.create_publishing_history(
        db_session,
        history_data,
        published_at=published_at,
    )

    assert history.id is not None
    assert history.article_id == article.id
    assert history.status == "published"
    assert history.destination == "GitHub Pages"
    assert history.published_at == published_at
    assert history.error_message is None


def test_create_publishing_history_article_not_found(
    db_session: Session,
):
    history_data = PublishingHistoryCreate(
        article_id=999,
        status="published",
    )

    with pytest.raises(ValueError, match="Article does not exist"):
        publishing_history_service.create_publishing_history(
            db_session,
            history_data,
        )


def test_get_publishing_history(db_session: Session):
    article = create_test_article(db_session)

    history = create_test_history(
        db_session,
        article.id,
    )

    result = publishing_history_service.get_publishing_history(
        db_session,
        history.id,
    )

    assert result is not None
    assert result.id == history.id
    assert result.article_id == article.id
    assert result.status == "published"


def test_get_publishing_history_not_found(db_session: Session):
    result = publishing_history_service.get_publishing_history(
        db_session,
        999,
    )

    assert result is None


def test_get_article_publishing_history(db_session: Session):
    article = create_test_article(db_session)

    first_history = create_test_history(
        db_session,
        article.id,
        status="scheduled",
    )

    second_history = create_test_history(
        db_session,
        article.id,
        status="published",
    )

    histories = (
        publishing_history_service.get_article_publishing_history(
            db_session,
            article.id,
        )
    )

    assert len(histories) == 2
    assert histories[0].id == second_history.id
    assert histories[1].id == first_history.id


def test_get_article_publishing_history_pagination(
    db_session: Session,
):
    article = create_test_article(db_session)

    for status in ["draft", "scheduled", "published"]:
        create_test_history(
            db_session,
            article.id,
            status=status,
        )

    histories = (
        publishing_history_service.get_article_publishing_history(
            db_session,
            article.id,
            skip=1,
            limit=1,
        )
    )

    assert len(histories) == 1
    assert histories[0].status == "scheduled"


def test_get_all_publishing_history(db_session: Session):
    first_article = create_test_article(db_session)

    second_article = Article(
        title="Second article",
        content="Second article content",
    )

    db_session.add(second_article)
    db_session.commit()
    db_session.refresh(second_article)

    first_history = create_test_history(
        db_session,
        first_article.id,
        status="scheduled",
    )

    second_history = create_test_history(
        db_session,
        second_article.id,
        status="published",
    )

    histories = publishing_history_service.get_all_publishing_history(
        db_session,
    )

    assert len(histories) == 2
    assert histories[0].id == second_history.id
    assert histories[1].id == first_history.id


def test_get_all_publishing_history_pagination(
    db_session: Session,
):
    article = create_test_article(db_session)

    for status in ["draft", "scheduled", "published"]:
        create_test_history(
            db_session,
            article.id,
            status=status,
        )

    histories = publishing_history_service.get_all_publishing_history(
        db_session,
        skip=1,
        limit=1,
    )

    assert len(histories) == 1
    assert histories[0].status == "scheduled"
