
import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool

import app.models  # noqa: F401
from app.database.connection import Base
from app.models.notification import Notification
from app.services import notification_service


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


def create_test_notification(
    db_session: Session,
    title: str = "Test notification",
    is_read: bool = False,
) -> Notification:
    notification = Notification(
        title=title,
        message="This is a test notification.",
        notification_type="publishing",
        is_read=is_read,
    )

    db_session.add(notification)
    db_session.commit()
    db_session.refresh(notification)

    return notification


def test_create_notification(db_session: Session):
    notification = notification_service.create_notification(
        db_session,
        {
            "title": "Article published",
            "message": "Your article was published successfully.",
            "notification_type": "publishing",
        },
    )

    assert notification.id is not None
    assert notification.title == "Article published"
    assert notification.message == "Your article was published successfully."
    assert notification.notification_type == "publishing"
    assert notification.is_read is False
    assert notification.article_id is None


def test_get_notification(db_session: Session):
    notification = create_test_notification(db_session)

    result = notification_service.get_notification(
        db_session,
        notification.id,
    )

    assert result is not None
    assert result.id == notification.id
    assert result.title == notification.title


def test_get_notification_not_found(db_session: Session):
    result = notification_service.get_notification(
        db_session,
        999,
    )

    assert result is None


def test_get_notifications(db_session: Session):
    first = create_test_notification(
        db_session,
        title="First notification",
    )

    second = create_test_notification(
        db_session,
        title="Second notification",
    )

    notifications = notification_service.get_notifications(
        db_session,
    )

    assert len(notifications) == 2
    assert notifications[0].id == second.id
    assert notifications[1].id == first.id


def test_get_notifications_filter_by_read_status(
    db_session: Session,
):
    create_test_notification(
        db_session,
        title="Unread notification",
        is_read=False,
    )

    read_notification = create_test_notification(
        db_session,
        title="Read notification",
        is_read=True,
    )

    notifications = notification_service.get_notifications(
        db_session,
        is_read=True,
    )

    assert len(notifications) == 1
    assert notifications[0].id == read_notification.id


def test_get_notifications_pagination(db_session: Session):
    create_test_notification(db_session, title="First")
    create_test_notification(db_session, title="Second")
    third = create_test_notification(db_session, title="Third")

    notifications = notification_service.get_notifications(
        db_session,
        skip=0,
        limit=1,
    )

    assert len(notifications) == 1
    assert notifications[0].id == third.id


def test_update_notification(db_session: Session):
    notification = create_test_notification(db_session)

    result = notification_service.update_notification(
        db_session,
        notification.id,
        {"is_read": True},
    )

    assert result is not None
    assert result.is_read is True


def test_update_notification_not_found(db_session: Session):
    result = notification_service.update_notification(
        db_session,
        999,
        {"is_read": True},
    )

    assert result is None


def test_mark_notification_as_read(db_session: Session):
    notification = create_test_notification(db_session)

    result = notification_service.mark_notification_as_read(
        db_session,
        notification.id,
    )

    assert result is not None
    assert result.is_read is True


def test_mark_all_notifications_as_read(db_session: Session):
    create_test_notification(
        db_session,
        title="First",
    )

    create_test_notification(
        db_session,
        title="Second",
    )

    result = notification_service.mark_all_notifications_as_read(
        db_session,
    )

    assert result == 2

    notifications = notification_service.get_notifications(
        db_session,
        is_read=False,
    )

    assert len(notifications) == 0


def test_get_unread_notification_count(db_session: Session):
    create_test_notification(
        db_session,
        title="Unread one",
        is_read=False,
    )

    create_test_notification(
        db_session,
        title="Unread two",
        is_read=False,
    )

    create_test_notification(
        db_session,
        title="Already read",
        is_read=True,
    )

    count = notification_service.get_unread_notification_count(
        db_session,
    )

    assert count == 2


def test_delete_notification(db_session: Session):
    notification = create_test_notification(db_session)

    result = notification_service.delete_notification(
        db_session,
        notification.id,
    )

    assert result is True
    assert notification_service.get_notification(
        db_session,
        notification.id,
    ) is None


def test_delete_notification_not_found(db_session: Session):
    result = notification_service.delete_notification(
        db_session,
        999,
    )

    assert result is False
