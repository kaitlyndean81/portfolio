
from fastapi import APIRouter, Depends, HTTPException, Query, Response, status
from sqlalchemy.orm import Session

from app.database.dependencies import get_db
from app.models.notification import Notification
from app.schemas.notification import (
    NotificationCreate,
    NotificationResponse,
    NotificationUpdate,
)
from app.services.notification_service import (
    create_notification,
    delete_notification,
    get_notification,
    get_notifications,
    get_unread_notification_count,
    mark_all_notifications_as_read,
    mark_notification_as_read,
    update_notification,
)

router = APIRouter(
    prefix="/notifications",
    tags=["Notifications"],
)


def notification_to_response(
    notification: Notification,
) -> NotificationResponse:
    return NotificationResponse(
        id=notification.id,
        title=notification.title,
        message=notification.message,
        notification_type=notification.notification_type,
        is_read=notification.is_read,
        article_id=notification.article_id,
        created_at=notification.created_at,
    )


@router.post(
    "/",
    response_model=NotificationResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_notification_endpoint(
    notification_data: NotificationCreate,
    db: Session = Depends(get_db),
):
    notification = create_notification(db, notification_data)
    return notification_to_response(notification)


@router.get(
    "/",
    response_model=list[NotificationResponse],
)
def get_notifications_endpoint(
    is_read: bool | None = None,
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=100),
    db: Session = Depends(get_db),
):
    notifications = get_notifications(
        db,
        is_read=is_read,
        skip=skip,
        limit=limit,
    )

    return [
        notification_to_response(notification)
        for notification in notifications
    ]


@router.get(
    "/unread/count",
    response_model=dict[str, int],
)
def get_unread_notification_count_endpoint(
    db: Session = Depends(get_db),
):
    count = get_unread_notification_count(db)
    return {"unread_count": count}


@router.post(
    "/read-all",
    response_model=dict[str, int],
)
def mark_all_notifications_as_read_endpoint(
    db: Session = Depends(get_db),
):
    count = mark_all_notifications_as_read(db)
    return {"updated_count": count}


@router.get(
    "/{notification_id}",
    response_model=NotificationResponse,
)
def get_notification_endpoint(
    notification_id: int,
    db: Session = Depends(get_db),
):
    notification = get_notification(db, notification_id)

    if notification is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Notification not found.",
        )

    return notification_to_response(notification)


@router.patch(
    "/{notification_id}",
    response_model=NotificationResponse,
)
def update_notification_endpoint(
    notification_id: int,
    notification_data: NotificationUpdate,
    db: Session = Depends(get_db),
):
    notification = update_notification(
        db,
        notification_id,
        notification_data,
    )

    if notification is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Notification not found.",
        )

    return notification_to_response(notification)


@router.post(
    "/{notification_id}/read",
    response_model=NotificationResponse,
)
def mark_notification_as_read_endpoint(
    notification_id: int,
    db: Session = Depends(get_db),
):
    notification = mark_notification_as_read(db, notification_id)

    if notification is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Notification not found.",
        )

    return notification_to_response(notification)


@router.delete(
    "/{notification_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_notification_endpoint(
    notification_id: int,
    db: Session = Depends(get_db),
):
    deleted = delete_notification(db, notification_id)

    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Notification not found.",
        )

    return Response(status_code=status.HTTP_204_NO_CONTENT)
