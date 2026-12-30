
import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool

import app.models  # noqa: F401
from app.database.connection import Base
from app.schemas.tag import TagCreate, TagUpdate
from app.services import tag_service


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


def test_create_tag(db_session: Session):
    tag_data = TagCreate(name="Wildlife")

    tag = tag_service.create_tag(db_session, tag_data)

    assert tag.id is not None
    assert tag.name == "Wildlife"


def test_get_tag(db_session: Session):
    tag_data = TagCreate(name="Conservation")

    created_tag = tag_service.create_tag(db_session, tag_data)

    tag = tag_service.get_tag(db_session, created_tag.id)

    assert tag is not None
    assert tag.id == created_tag.id
    assert tag.name == "Conservation"


def test_get_tag_not_found(db_session: Session):
    tag = tag_service.get_tag(db_session, 999)

    assert tag is None


def test_get_tags(db_session: Session):
    tags = [
        TagCreate(name="Wildlife"),
        TagCreate(name="Ecology"),
        TagCreate(name="Conservation"),
    ]

    for tag_data in tags:
        tag_service.create_tag(db_session, tag_data)

    results = tag_service.get_tags(db_session)

    assert len(results) == 3
    assert [tag.name for tag in results] == [
        "Conservation",
        "Ecology",
        "Wildlife",
    ]


def test_get_tags_pagination(db_session: Session):
    tags = [
        TagCreate(name="Alpha"),
        TagCreate(name="Beta"),
        TagCreate(name="Gamma"),
    ]

    for tag_data in tags:
        tag_service.create_tag(db_session, tag_data)

    results = tag_service.get_tags(
        db_session,
        skip=1,
        limit=1,
    )

    assert len(results) == 1
    assert results[0].name == "Beta"


def test_update_tag(db_session: Session):
    tag_data = TagCreate(name="Nature")

    created_tag = tag_service.create_tag(db_session, tag_data)

    update_data = TagUpdate(name="Environmental Science")

    updated_tag = tag_service.update_tag(
        db_session,
        created_tag.id,
        update_data,
    )

    assert updated_tag is not None
    assert updated_tag.name == "Environmental Science"


def test_update_tag_not_found(db_session: Session):
    update_data = TagUpdate(name="Missing")

    tag = tag_service.update_tag(
        db_session,
        999,
        update_data,
    )

    assert tag is None


def test_delete_tag(db_session: Session):
    tag_data = TagCreate(name="Temporary")

    created_tag = tag_service.create_tag(db_session, tag_data)

    result = tag_service.delete_tag(db_session, created_tag.id)

    assert result is True
    assert tag_service.get_tag(db_session, created_tag.id) is None


def test_delete_tag_not_found(db_session: Session):
    result = tag_service.delete_tag(db_session, 999)

    assert result is False
