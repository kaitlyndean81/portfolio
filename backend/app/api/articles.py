from fastapi import APIRouter, Depends, HTTPException, Query, Response, status
from sqlalchemy.orm import Session

from app.database.dependencies import get_db
from app.models.article import Article
from app.schemas.article import ArticleCreate, ArticleResponse, ArticleUpdate
from app.services.article_service import (
    create_article,
    delete_article,
    get_article,
    get_articles,
    get_trashed_articles,
    permanently_delete_article,
    restore_article,
    update_article,
)

router = APIRouter(
    prefix="/articles",
    tags=["Articles"],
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
    "/",
    response_model=ArticleResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_article_endpoint(
    article_data: ArticleCreate,
    db: Session = Depends(get_db),
):
    try:
        article = create_article(db, article_data)
    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error),
        ) from error

    return article_to_response(article)


@router.get(
    "/",
    response_model=list[ArticleResponse],
)
def get_articles_endpoint(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=100),
    db: Session = Depends(get_db),
):
    articles = get_articles(db, skip=skip, limit=limit)

    return [article_to_response(article) for article in articles]


@router.get(
    "/trash",
    response_model=list[ArticleResponse],
)
def get_trashed_articles_endpoint(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=100),
    db: Session = Depends(get_db),
):
    articles = get_trashed_articles(db, skip=skip, limit=limit)

    return [article_to_response(article) for article in articles]


@router.get(
    "/{article_id}",
    response_model=ArticleResponse,
)
def get_article_endpoint(
    article_id: int,
    db: Session = Depends(get_db),
):
    article = get_article(db, article_id)

    if article is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Article not found.",
        )

    return article_to_response(article)


@router.patch(
    "/{article_id}",
    response_model=ArticleResponse,
)
def update_article_endpoint(
    article_id: int,
    article_data: ArticleUpdate,
    db: Session = Depends(get_db),
):
    try:
        article = update_article(db, article_id, article_data)
    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error),
        ) from error

    if article is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Article not found.",
        )

    return article_to_response(article)


@router.delete(
    "/{article_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_article_endpoint(
    article_id: int,
    db: Session = Depends(get_db),
):
    deleted = delete_article(db, article_id)

    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Article not found.",
        )

    return Response(status_code=status.HTTP_204_NO_CONTENT)


@router.post(
    "/{article_id}/restore",
    response_model=ArticleResponse,
)
def restore_article_endpoint(
    article_id: int,
    db: Session = Depends(get_db),
):
    article = restore_article(db, article_id)

    if article is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Trashed article not found.",
        )

    return article_to_response(article)


@router.delete(
    "/{article_id}/permanent",
    status_code=status.HTTP_204_NO_CONTENT,
)
def permanently_delete_article_endpoint(
    article_id: int,
    db: Session = Depends(get_db),
):
    deleted = permanently_delete_article(db, article_id)

    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Trashed article not found.",
        )

    return Response(status_code=status.HTTP_204_NO_CONTENT)
