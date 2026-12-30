
import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool

import app.models  # noqa: F401
from app.database.connection import Base
from app.schemas.category import CategoryCreate, CategoryUpdate
from app.services import category_service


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


def test_create_category(db_session: Session):
    category_data = CategoryCreate(
        name="Research",
        description="Nature research articles.",
    )

    category = category_service.create_category(
        db_session,
        category_data,
    )

    assert category.id is not None
    assert category.name == "Research"
    assert category.description == "Nature research articles."


def test_get_category(db_session: Session):
    category_data = CategoryCreate(
        name="Wildlife",
        description="Wildlife articles.",
    )

    created_category = category_service.create_category(
        db_session,
        category_data,
    )

    category = category_service.get_category(
        db_session,
        created_category.id,
    )

    assert category is not None
    assert category.id == created_category.id
    assert category.name == "Wildlife"


def test_get_category_not_found(db_session: Session):
    category = category_service.get_category(db_session, 999)

    assert category is None


def test_get_categories(db_session: Session):
    categories = [
        CategoryCreate(name="Wildlife"),
        CategoryCreate(name="Ecology"),
        CategoryCreate(name="Conservation"),
    ]

    for category_data in categories:
        category_service.create_category(db_session, category_data)

    results = category_service.get_categories(db_session)

    assert len(results) == 3
    assert [category.name for category in results] == [
        "Conservation",
        "Ecology",
        "Wildlife",
    ]


def test_get_categories_pagination(db_session: Session):
    categories = [
        CategoryCreate(name="Alpha"),
        CategoryCreate(name="Beta"),
        CategoryCreate(name="Gamma"),
    ]

    for category_data in categories:
        category_service.create_category(db_session, category_data)

    results = category_service.get_categories(
        db_session,
        skip=1,
        limit=1,
    )

    assert len(results) == 1
    assert results[0].name == "Beta"


def test_update_category(db_session: Session):
    category_data = CategoryCreate(
        name="Nature",
        description="Nature articles.",
    )

    created_category = category_service.create_category(
        db_session,
        category_data,
    )

    update_data = CategoryUpdate(
        name="Environmental Science",
        description="Environmental research articles.",
    )

    updated_category = category_service.update_category(
        db_session,
        created_category.id,
        update_data,
    )

    assert updated_category is not None
    assert updated_category.name == "Environmental Science"
    assert updated_category.description == (
        "Environmental research articles."
    )


def test_update_category_not_found(db_session: Session):
    update_data = CategoryUpdate(name="Missing")

    category = category_service.update_category(
        db_session,
        999,
        update_data,
    )

    assert category is None


def test_delete_category(db_session: Session):
    category_data = CategoryCreate(name="Temporary")

    created_category = category_service.create_category(
        db_session,
        category_data,
    )

    result = category_service.delete_category(
        db_session,
        created_category.id,
    )

    assert result is True
    assert category_service.get_category(
        db_session,
        created_category.id,
    ) is None


def test_delete_category_not_found(db_session: Session):
    result = category_service.delete_category(db_session, 999)

    assert result is False
