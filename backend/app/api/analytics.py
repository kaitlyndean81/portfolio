
from datetime import date

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session

from app.database.dependencies import get_db
from app.schemas.analytics import AnalyticsCreate, AnalyticsResponse
from app.services.analytics_service import (
    create_analytics,
    get_analytics,
    get_analytics_records,
    get_total_page_views,
    get_total_unique_visitors,
)

router = APIRouter(
    prefix="/analytics",
    tags=["Analytics"],
)


@router.post(
    "/",
    response_model=AnalyticsResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_analytics_endpoint(
    analytics_data: AnalyticsCreate,
    db: Session = Depends(get_db),
):
    return create_analytics(db, analytics_data)


@router.get(
    "/",
    response_model=list[AnalyticsResponse],
)
def get_analytics_records_endpoint(
    article_id: int | None = None,
    start_date: date | None = None,
    end_date: date | None = None,
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=100),
    db: Session = Depends(get_db),
):
    if (
        start_date is not None
        and end_date is not None
        and start_date > end_date
    ):
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_CONTENT,
            detail="Start date cannot be later than end date.",
        )

    return get_analytics_records(
        db,
        article_id=article_id,
        start_date=start_date,
        end_date=end_date,
        skip=skip,
        limit=limit,
    )


@router.get(
    "/totals/page-views",
    response_model=dict[str, int],
)
def get_total_page_views_endpoint(
    article_id: int | None = None,
    db: Session = Depends(get_db),
):
    total = get_total_page_views(db, article_id=article_id)
    return {"total_page_views": total}


@router.get(
    "/totals/unique-visitors",
    response_model=dict[str, int],
)
def get_total_unique_visitors_endpoint(
    article_id: int | None = None,
    db: Session = Depends(get_db),
):
    total = get_total_unique_visitors(
        db,
        article_id=article_id,
    )
    return {"total_unique_visitors": total}


@router.get(
    "/{analytics_id}",
    response_model=AnalyticsResponse,
)
def get_analytics_endpoint(
    analytics_id: int,
    db: Session = Depends(get_db),
):
    analytics = get_analytics(db, analytics_id)

    if analytics is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Analytics record not found.",
        )

    return analytics
