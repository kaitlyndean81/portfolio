
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.database.dependencies import get_db
from app.models.publishing_history import PublishingHistory
from app.schemas.publishing_history import (
    PublishingHistoryCreate,
    PublishingHistoryResponse,
)
from app.services.publishing_history_service import (
    create_publishing_history,
    get_all_publishing_history,
    get_article_publishing_history,
    get_publishing_history,
)

router = APIRouter(
    prefix="/publishing-history",
    tags=["Publishing History"],
)


def publishing_history_to_response(
    history: PublishingHistory,
) -> PublishingHistoryResponse:
    return PublishingHistoryResponse(
        id=history.id,
        article_id=history.article_id,
        status=history.status,
        destination=history.destination,
        error_message=history.error_message,
        published_at=history.published_at,
        created_at=history.created_at,
    )


@router.post(
    "/",
    response_model=PublishingHistoryResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_publishing_history_endpoint(
    history_data: PublishingHistoryCreate,
    db: Session = Depends(get_db),
):
    try:
        history = create_publishing_history(db, history_data)
    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error),
        ) from error

    return publishing_history_to_response(history)


@router.get(
    "/",
    response_model=list[PublishingHistoryResponse],
)
def get_all_publishing_history_endpoint(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=100),
    db: Session = Depends(get_db),
):
    histories = get_all_publishing_history(
        db,
        skip=skip,
        limit=limit,
    )

    return [
        publishing_history_to_response(history)
        for history in histories
    ]


@router.get(
    "/article/{article_id}",
    response_model=list[PublishingHistoryResponse],
)
def get_article_publishing_history_endpoint(
    article_id: int,
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=100),
    db: Session = Depends(get_db),
):
    histories = get_article_publishing_history(
        db,
        article_id,
        skip=skip,
        limit=limit,
    )

    return [
        publishing_history_to_response(history)
        for history in histories
    ]


@router.get(
    "/{history_id}",
    response_model=PublishingHistoryResponse,
)
def get_publishing_history_endpoint(
    history_id: int,
    db: Session = Depends(get_db),
):
    history = get_publishing_history(db, history_id)

    if history is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Publishing history record not found.",
        )

    return publishing_history_to_response(history)
