
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models.notification import Notification
from app.schemas.notification import NotificationCreate, NotificationUpdate


def create_notification(
    db: Session,
    notification_data: NotificationCreate | dict,
) -> Notification:
    validated_data = NotificationCreate.model_validate(notification_data)

    notification = Notification(**validated_data.model_dump())

    try:
        db.add(notification)
        db.commit()
        db.refresh(notification)
    except Exception:
        db.rollback()
        raise

    return notification


def get_notification(
    db: Session,
    notification_id: int,
) -> Notification | None:
    return db.get(Notification, notification_id)


def get_notifications(
    db: Session,
    is_read: bool | None = None,
    skip: int = 0,
    limit: int = 100,
) -> list[Notification]:
    statement = select(Notification)

    if is_read is not None:
        statement = statement.where(Notification.is_read == is_read)

    statement = (
        statement
        .order_by(
            Notification.created_at.desc(),
            Notification.id.desc(),
        )
        .offset(skip)
        .limit(limit)
    )

    return list(db.scalars(statement).all())


def update_notification(
    db: Session,
    notification_id: int,
    notification_data: NotificationUpdate | dict,
) -> Notification | None:
    notification = db.get(Notification, notification_id)

    if notification is None:
        return None

    validated_data = NotificationUpdate.model_validate(notification_data)
    update_data = validated_data.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(notification, field, value)

    try:
        db.commit()
        db.refresh(notification)
    except Exception:
        db.rollback()
        raise

    return notification


def mark_notification_as_read(
    db: Session,
    notification_id: int,
) -> Notification | None:
    return update_notification(
        db,
        notification_id,
        {"is_read": True},
    )


def mark_all_notifications_as_read(db: Session) -> int:
    notifications = db.scalars(
        select(Notification).where(Notification.is_read.is_(False))
    ).all()

    if not notifications:
        return 0

    for notification in notifications:
        notification.is_read = True

    try:
        db.commit()
    except Exception:
        db.rollback()
        raise

    return len(notifications)


def get_unread_notification_count(db: Session) -> int:
    statement = select(func.count()).select_from(Notification).where(
        Notification.is_read.is_(False)
    )

    return db.scalar(statement) or 0


def delete_notification(
    db: Session,
    notification_id: int,
) -> bool:
    notification = db.get(Notification, notification_id)

    if notification is None:
        return False

    try:
        db.delete(notification)
        db.commit()
    except Exception:
        db.rollback()
        raise

    return True
