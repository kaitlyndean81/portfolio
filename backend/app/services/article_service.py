
from datetime import UTC, datetime, timedelta

from sqlalchemy import delete, select
from sqlalchemy.orm import Session

from app.models.article import Article
from app.models.tag import Tag
from app.schemas.article import ArticleCreate, ArticleUpdate


def create_article(db: Session, article_data: ArticleCreate) -> Article:
    article_values = article_data.model_dump(exclude={"tag_ids"})
    tag_ids = article_data.tag_ids

    article = Article(**article_values)

    if tag_ids:
        tags = db.scalars(
            select(Tag).where(Tag.id.in_(tag_ids))
        ).all()

        if len(tags) != len(set(tag_ids)):
            raise ValueError("One or more tag IDs do not exist.")

        article.tags = list(tags)

    try:
        db.add(article)
        db.commit()
        db.refresh(article)
    except Exception:
        db.rollback()
        raise

    return article


def get_article(db: Session, article_id: int) -> Article | None:
    return db.get(Article, article_id)


def get_articles(
    db: Session,
    skip: int = 0,
    limit: int = 100,
) -> list[Article]:
    statement = (
        select(Article)
        .where(Article.status != "trash")
        .order_by(Article.created_at.desc())
        .offset(skip)
        .limit(limit)
    )

    return list(db.scalars(statement).all())


def update_article(
    db: Session,
    article_id: int,
    article_data: ArticleUpdate,
) -> Article | None:
    article = db.get(Article, article_id)

    if article is None:
        return None

    update_data = article_data.model_dump(exclude_unset=True)
    tag_ids = update_data.pop("tag_ids", None)

    if tag_ids is not None:
        tags = db.scalars(
            select(Tag).where(Tag.id.in_(tag_ids))
        ).all()

        if len(tags) != len(set(tag_ids)):
            raise ValueError("One or more tag IDs do not exist.")

        article.tags = list(tags)

    new_status = update_data.get("status")

    if new_status == "trash" and article.status != "trash":
        article.deleted_at = datetime.now(UTC)
    elif new_status is not None and new_status != "trash":
        article.deleted_at = None

    for field, value in update_data.items():
        setattr(article, field, value)

    try:
        db.commit()
        db.refresh(article)
    except Exception:
        db.rollback()
        raise

    return article


def delete_article(db: Session, article_id: int) -> bool:
    article = db.get(Article, article_id)

    if article is None:
        return False

    if article.status != "trash":
        article.status = "trash"
        article.deleted_at = datetime.now(UTC)

    try:
        db.commit()
        db.refresh(article)
    except Exception:
        db.rollback()
        raise

    return True


def restore_article(db: Session, article_id: int) -> Article | None:
    article = db.get(Article, article_id)

    if article is None or article.status != "trash":
        return None

    article.status = "draft"
    article.deleted_at = None

    try:
        db.commit()
        db.refresh(article)
    except Exception:
        db.rollback()
        raise

    return article


def purge_expired_articles(db: Session) -> int:
    cutoff = datetime.now(UTC) - timedelta(days=30)

    statement = (
        delete(Article)
        .where(
            Article.status == "trash",
            Article.deleted_at < cutoff,
        )
        .execution_options(synchronize_session=False)
    )

    try:
        result = db.execute(statement)
        db.commit()
    except Exception:
        db.rollback()
        raise

    return result.rowcount or 0


def get_trashed_articles(
    db: Session,
    skip: int = 0,
    limit: int = 100,
) -> list[Article]:
    purge_expired_articles(db)

    statement = (
        select(Article)
        .where(Article.status == "trash")
        .order_by(Article.deleted_at.desc())
        .offset(skip)
        .limit(limit)
    )

    return list(db.scalars(statement).all())


def permanently_delete_article(db: Session, article_id: int) -> bool:
    article = db.get(Article, article_id)

    if article is None or article.status != "trash":
        return False

    try:
        db.delete(article)
        db.commit()
    except Exception:
        db.rollback()
        raise

    return True
