
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.article import Article
from app.models.article_version import ArticleVersion
from app.schemas.article_version import ArticleVersionCreate


def create_article_version(
    db: Session,
    version_data: ArticleVersionCreate,
) -> ArticleVersion:
    article = db.get(Article, version_data.article_id)

    if article is None:
        raise ValueError("Article does not exist.")

    version = ArticleVersion(**version_data.model_dump())

    try:
        db.add(version)
        db.commit()
        db.refresh(version)
    except Exception:
        db.rollback()
        raise

    return version


def get_article_version(
    db: Session,
    version_id: int,
) -> ArticleVersion | None:
    return db.get(ArticleVersion, version_id)


def get_article_versions(
    db: Session,
    article_id: int,
    skip: int = 0,
    limit: int = 100,
) -> list[ArticleVersion]:
    statement = (
        select(ArticleVersion)
        .where(ArticleVersion.article_id == article_id)
        .order_by(
            ArticleVersion.created_at.desc(),
            ArticleVersion.id.desc(),
        )
        .offset(skip)
        .limit(limit)
    )

    return list(db.scalars(statement).all())


def restore_article_version(
    db: Session,
    version_id: int,
) -> Article | None:
    version = db.get(ArticleVersion, version_id)

    if version is None:
        return None

    article = db.get(Article, version.article_id)

    if article is None:
        return None

    current_version = ArticleVersion(
        article_id=article.id,
        title=article.title,
        content=article.content,
        version_note="Automatic snapshot before restoring an earlier version.",
    )

    article.title = version.title
    article.content = version.content

    try:
        db.add(current_version)
        db.commit()
        db.refresh(article)
    except Exception:
        db.rollback()
        raise

    return article
