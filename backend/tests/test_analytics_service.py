
from datetime import date

import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool

import app.models  # noqa: F401
from app.database.connection import Base
from app.models.analytics import Analytics
from app.schemas.analytics import AnalyticsCreate
from app.services import analytics_service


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


def create_test_analytics(
    db_session: Session,
    recorded_date: date = date(2026, 12, 29),
    article_id: int | None = None,
    page_views: int = 100,
    unique_visitors: int = 75,
    referral_source: str | None = "Google",
    country: str | None = "United States",
    device_type: str | None = "Desktop",
) -> Analytics:
    analytics = Analytics(
        article_id=article_id,
        recorded_date=recorded_date,
        page_views=page_views,
        unique_visitors=unique_visitors,
        referral_source=referral_source,
        country=country,
        device_type=device_type,
    )

    db_session.add(analytics)
    db_session.commit()
    db_session.refresh(analytics)

    return analytics


def test_create_analytics(db_session: Session):
    analytics_data = AnalyticsCreate(
        article_id=1,
        recorded_date=date(2026, 12, 29),
        page_views=150,
        unique_visitors=100,
        referral_source="Google",
        country="United States",
        device_type="Desktop",
    )

    analytics = analytics_service.create_analytics(
        db_session,
        analytics_data,
    )

    assert analytics.id is not None
    assert analytics.article_id == 1
    assert analytics.recorded_date == date(2026, 12, 29)
    assert analytics.page_views == 150
    assert analytics.unique_visitors == 100
    assert analytics.referral_source == "Google"
    assert analytics.country == "United States"
    assert analytics.device_type == "Desktop"


def test_create_analytics_with_default_values(db_session: Session):
    analytics_data = AnalyticsCreate(
        recorded_date=date(2026, 12, 29),
    )

    analytics = analytics_service.create_analytics(
        db_session,
        analytics_data,
    )

    assert analytics.page_views == 0
    assert analytics.unique_visitors == 0
    assert analytics.article_id is None
    assert analytics.referral_source is None
    assert analytics.country is None
    assert analytics.device_type is None


def test_get_analytics(db_session: Session):
    analytics = create_test_analytics(db_session)

    result = analytics_service.get_analytics(
        db_session,
        analytics.id,
    )

    assert result is not None
    assert result.id == analytics.id
    assert result.page_views == 100


def test_get_analytics_not_found(db_session: Session):
    result = analytics_service.get_analytics(
        db_session,
        999,
    )

    assert result is None


def test_get_analytics_records(db_session: Session):
    first = create_test_analytics(
        db_session,
        recorded_date=date(2026, 12, 27),
    )

    second = create_test_analytics(
        db_session,
        recorded_date=date(2026, 12, 29),
    )

    records = analytics_service.get_analytics_records(
        db_session,
    )

    assert len(records) == 2
    assert records[0].id == second.id
    assert records[1].id == first.id


def test_get_analytics_records_filter_by_article(
    db_session: Session,
):
    create_test_analytics(
        db_session,
        article_id=1,
    )

    second = create_test_analytics(
        db_session,
        article_id=2,
    )

    records = analytics_service.get_analytics_records(
        db_session,
        article_id=2,
    )

    assert len(records) == 1
    assert records[0].id == second.id


def test_get_analytics_records_filter_by_date_range(
    db_session: Session,
):
    create_test_analytics(
        db_session,
        recorded_date=date(2026, 12, 20),
    )

    second = create_test_analytics(
        db_session,
        recorded_date=date(2026, 12, 25),
    )

    create_test_analytics(
        db_session,
        recorded_date=date(2026, 12, 29),
    )

    records = analytics_service.get_analytics_records(
        db_session,
        start_date=date(2026, 12, 24),
        end_date=date(2026, 12, 26),
    )

    assert len(records) == 1
    assert records[0].id == second.id


def test_get_analytics_records_pagination(db_session: Session):
    first = create_test_analytics(
        db_session,
        recorded_date=date(2026, 12, 27),
    )

    create_test_analytics(
        db_session,
        recorded_date=date(2026, 12, 28),
    )

    records = analytics_service.get_analytics_records(
        db_session,
        skip=1,
        limit=1,
    )

    assert len(records) == 1
    assert records[0].id == first.id


def test_get_total_page_views(db_session: Session):
    create_test_analytics(
        db_session,
        page_views=100,
    )

    create_test_analytics(
        db_session,
        page_views=250,
    )

    total = analytics_service.get_total_page_views(
        db_session,
    )

    assert total == 350


def test_get_total_page_views_filter_by_article(
    db_session: Session,
):
    create_test_analytics(
        db_session,
        article_id=1,
        page_views=100,
    )

    create_test_analytics(
        db_session,
        article_id=2,
        page_views=250,
    )

    total = analytics_service.get_total_page_views(
        db_session,
        article_id=1,
    )

    assert total == 100


def test_get_total_unique_visitors(db_session: Session):
    create_test_analytics(
        db_session,
        unique_visitors=75,
    )

    create_test_analytics(
        db_session,
        unique_visitors=125,
    )

    total = analytics_service.get_total_unique_visitors(
        db_session,
    )

    assert total == 200


def test_get_total_unique_visitors_with_no_records(
    db_session: Session,
):
    total = analytics_service.get_total_unique_visitors(
        db_session,
    )

    assert total == 0


def test_get_total_page_views_with_no_records(
    db_session: Session,
):
    total = analytics_service.get_total_page_views(
        db_session,
    )

    assert total == 0
