from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.database.dependencies import get_db
from app.models.article import Article
from app.models.article_version import ArticleVersion
from app.schemas.article import ArticleResponse
from app.schemas.article_version import (
    ArticleVersionCreate,
    ArticleVersionResponse,
)
from app.services.article_version_service import (
    create_article_version,
    get_article_version,
    get_article_versions,
    restore_article_version,
)

router = APIRouter(
    prefix="/articles",
    tags=["Article Version History"],
)


def version_to_response(version: ArticleVersion) -> ArticleVersionResponse:
    return ArticleVersionResponse(
        id=version.id,
        article_id=version.article_id,
        title=version.title,
        content=version.content,
        version_note=version.version_note,
        created_at=version.created_at,
    )


def article_to_response(article: Article) -> ArticleResponse:
    return ArticleResponse(
        id=article.id,
        title=article.title,
        content=article.content,
        excerpt=article.excerpt,
        status=article.status,
        category_id=article.category_id,
        tag_ids=[tag.id for tag in article.tags],
        published_at=article.published_at,
        created_at=article.created_at,
        updated_at=article.updated_at,
    )


@router.post(
    "/{article_id}/versions",
    response_model=ArticleVersionResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_article_version_endpoint(
    article_id: int,
    version_data: ArticleVersionCreate,
    db: Session = Depends(get_db),
):
    if version_data.article_id != article_id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Article ID in the URL and request body must match.",
        )

    try:
        version = create_article_version(db, version_data)
    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error),
        ) from error

    return version_to_response(version)


@router.get(
    "/{article_id}/versions",
    response_model=list[ArticleVersionResponse],
)
def get_article_versions_endpoint(
    article_id: int,
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=100),
    db: Session = Depends(get_db),
):
    versions = get_article_versions(
        db,
        article_id,
        skip=skip,
        limit=limit,
    )

    return [version_to_response(version) for version in versions]


@router.get(
    "/versions/{version_id}",
    response_model=ArticleVersionResponse,
)
def get_article_version_endpoint(
    version_id: int,
    db: Session = Depends(get_db),
):
    version = get_article_version(db, version_id)

    if version is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Article version not found.",
        )

    return version_to_response(version)


@router.post(
    "/versions/{version_id}/restore",
    response_model=ArticleResponse,
)
def restore_article_version_endpoint(
    version_id: int,
    db: Session = Depends(get_db),
):
    article = restore_article_version(db, version_id)

    if article is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Article version or associated article not found.",
        )

    return article_to_response(article)
