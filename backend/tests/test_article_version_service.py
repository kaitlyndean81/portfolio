
import pytest
from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool

import app.models  # noqa: F401
from app.database.connection import Base
from app.models.article import Article
from app.models.article_version import ArticleVersion
from app.schemas.article_version import ArticleVersionCreate
from app.services import article_version_service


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
        title="Original Article",
        content="Original article content.",
    )

    db_session.add(article)
    db_session.commit()
    db_session.refresh(article)

    return article


def test_create_article_version(db_session: Session):
    article = create_test_article(db_session)

    version_data = ArticleVersionCreate(
        article_id=article.id,
        title="First Version",
        content="First version content.",
        version_note="Initial snapshot.",
    )

    version = article_version_service.create_article_version(
        db_session,
        version_data,
    )

    assert version.id is not None
    assert version.article_id == article.id
    assert version.title == "First Version"
    assert version.content == "First version content."
    assert version.version_note == "Initial snapshot."


def test_create_article_version_missing_article(
    db_session: Session,
):
    version_data = ArticleVersionCreate(
        article_id=999,
        title="Missing Article",
        content="This article does not exist.",
    )

    with pytest.raises(ValueError, match="Article does not exist"):
        article_version_service.create_article_version(
            db_session,
            version_data,
        )


def test_get_article_version(db_session: Session):
    article = create_test_article(db_session)

    version_data = ArticleVersionCreate(
        article_id=article.id,
        title="Saved Version",
        content="Saved content.",
    )

    created_version = article_version_service.create_article_version(
        db_session,
        version_data,
    )

    version = article_version_service.get_article_version(
        db_session,
        created_version.id,
    )

    assert version is not None
    assert version.id == created_version.id
    assert version.title == "Saved Version"


def test_get_article_version_not_found(db_session: Session):
    version = article_version_service.get_article_version(
        db_session,
        999,
    )

    assert version is None


def test_get_article_versions(db_session: Session):
    article = create_test_article(db_session)

    for number in range(3):
        version_data = ArticleVersionCreate(
            article_id=article.id,
            title=f"Version {number + 1}",
            content=f"Content {number + 1}",
        )

        article_version_service.create_article_version(
            db_session,
            version_data,
        )

    versions = article_version_service.get_article_versions(
        db_session,
        article.id,
    )

    assert len(versions) == 3
    assert [version.title for version in versions] == [
        "Version 3",
        "Version 2",
        "Version 1",
    ]


def test_get_article_versions_pagination(db_session: Session):
    article = create_test_article(db_session)

    for number in range(3):
        version_data = ArticleVersionCreate(
            article_id=article.id,
            title=f"Version {number + 1}",
            content=f"Content {number + 1}",
        )

        article_version_service.create_article_version(
            db_session,
            version_data,
        )

    versions = article_version_service.get_article_versions(
        db_session,
        article.id,
        skip=1,
        limit=1,
    )

    assert len(versions) == 1
    assert versions[0].title == "Version 2"


def test_get_article_versions_empty(db_session: Session):
    article = create_test_article(db_session)

    versions = article_version_service.get_article_versions(
        db_session,
        article.id,
    )

    assert versions == []


def test_restore_article_version(db_session: Session):
    article = create_test_article(db_session)

    version_data = ArticleVersionCreate(
        article_id=article.id,
        title="Older Title",
        content="Older content.",
    )

    version = article_version_service.create_article_version(
        db_session,
        version_data,
    )

    article.title = "Newer Title"
    article.content = "Newer content."
    db_session.commit()

    restored_article = article_version_service.restore_article_version(
        db_session,
        version.id,
    )

    assert restored_article is not None
    assert restored_article.title == "Older Title"
    assert restored_article.content == "Older content."

    saved_snapshot = db_session.scalars(
        select(ArticleVersion).where(
            ArticleVersion.version_note
            == "Automatic snapshot before restoring an earlier version."
        )
    ).one()

    assert saved_snapshot.title == "Newer Title"
    assert saved_snapshot.content == "Newer content."


def test_restore_article_version_not_found(db_session: Session):
    article = article_version_service.restore_article_version(
        db_session,
        999,
    )

    assert article is None
