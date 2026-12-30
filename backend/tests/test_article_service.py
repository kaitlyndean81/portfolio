import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool

from app.database.connection import Base
from app.schemas.article import ArticleCreate, ArticleUpdate
from app.services import article_service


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

    engine.dispose()


def test_create_article(db_session):
    article_data = ArticleCreate(
        title="My First Test Article",
        content="Testing my writing dashboard.",
    )

    article = article_service.create_article(
        db_session,
        article_data,
    )

    assert article.id is not None
    assert article.title == "My First Test Article"
    assert article.content == "Testing my writing dashboard."
    assert article.status == "draft"


def test_get_article(db_session):
    article_data = ArticleCreate(
        title="Article to Retrieve",
        content="Testing article retrieval.",
    )

    created_article = article_service.create_article(
        db_session,
        article_data,
    )

    article = article_service.get_article(
        db_session,
        created_article.id,
    )

    assert article is not None
    assert article.id == created_article.id
    assert article.title == "Article to Retrieve"


def test_get_articles(db_session):
    first_article = ArticleCreate(
        title="First Article",
        content="First test.",
    )

    second_article = ArticleCreate(
        title="Second Article",
        content="Second test.",
    )

    article_service.create_article(db_session, first_article)
    article_service.create_article(db_session, second_article)

    articles = article_service.get_articles(db_session)

    assert len(articles) == 2
    assert articles[0].title == "Second Article"
    assert articles[1].title == "First Article"

def test_update_article(db_session):
    article_data = ArticleCreate(
        title="Original Title",
        content="Original content.",
    )

    article = article_service.create_article(
        db_session,
        article_data,
    )

    update_data = ArticleUpdate(
        title="Updated Title",
        content="Updated content.",
    )

    updated_article = article_service.update_article(
        db_session,
        article.id,
        update_data,
    )

    assert updated_article is not None
    assert updated_article.title == "Updated Title"
    assert updated_article.content == "Updated content."

def test_delete_article(db_session):
    article_data = ArticleCreate(
        title="Article to Trash",
        content="Testing the trash feature.",
    )

    article = article_service.create_article(
        db_session,
        article_data,
    )

    result = article_service.delete_article(
        db_session,
        article.id,
    )

    assert result is True
    assert article.status == "trash"

def test_restore_article(db_session):
    article_data = ArticleCreate(
        title="Article to Restore",
        content="Testing article restoration.",
    )

    article = article_service.create_article(
        db_session,
        article_data,
    )

    article_service.delete_article(
        db_session,
        article.id,
    )

    restored_article = article_service.restore_article(
        db_session,
        article.id,
    )

    assert restored_article is not None
    assert restored_article.id == article.id
    assert restored_article.status == "draft"

def test_get_trashed_articles(db_session):
    first_article = ArticleCreate(
        title="Article in Trash",
        content="This article should appear in Trash.",
    )

    second_article = ArticleCreate(
        title="Article in Drafts",
        content="This article should not appear in Trash.",
    )

    trashed_article = article_service.create_article(
        db_session,
        first_article,
    )

    article_service.create_article(
        db_session,
        second_article,
    )

    article_service.delete_article(
        db_session,
        trashed_article.id,
    )

    trashed_articles = article_service.get_trashed_articles(
        db_session,
    )

    assert len(trashed_articles) == 1
    assert trashed_articles[0].title == "Article in Trash"
    assert trashed_articles[0].status == "trash"

def test_permanently_delete_article(db_session):
    article_data = ArticleCreate(
        title="Article to Permanently Delete",
        content="Testing permanent deletion.",
    )

    article = article_service.create_article(
        db_session,
        article_data,
    )

    # An article cannot be permanently deleted while it is a draft.
    result_before_trash = article_service.permanently_delete_article(
        db_session,
        article.id,
    )

    assert result_before_trash is False
    assert article_service.get_article(db_session, article.id) is not None

    # Move the article to Trash.
    article_service.delete_article(db_session, article.id)

    # Now permanent deletion should work.
    result_after_trash = article_service.permanently_delete_article(
        db_session,
        article.id,
    )

    assert result_after_trash is True
    assert article_service.get_article(db_session, article.id) is None