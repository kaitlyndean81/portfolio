
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.tag import Tag
from app.schemas.tag import TagCreate, TagUpdate


def create_tag(db: Session, tag_data: TagCreate) -> Tag:
    tag = Tag(**tag_data.model_dump())

    try:
        db.add(tag)
        db.commit()
        db.refresh(tag)
    except Exception:
        db.rollback()
        raise

    return tag


def get_tag(db: Session, tag_id: int) -> Tag | None:
    return db.get(Tag, tag_id)


def get_tags(
    db: Session,
    skip: int = 0,
    limit: int = 100,
) -> list[Tag]:
    statement = (
        select(Tag)
        .order_by(Tag.name.asc())
        .offset(skip)
        .limit(limit)
    )

    return list(db.scalars(statement).all())


def update_tag(
    db: Session,
    tag_id: int,
    tag_data: TagUpdate,
) -> Tag | None:
    tag = db.get(Tag, tag_id)

    if tag is None:
        return None

    update_data = tag_data.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(tag, field, value)

    try:
        db.commit()
        db.refresh(tag)
    except Exception:
        db.rollback()
        raise

    return tag


def delete_tag(db: Session, tag_id: int) -> bool:
    tag = db.get(Tag, tag_id)

    if tag is None:
        return False

    try:
        db.delete(tag)
        db.commit()
    except Exception:
        db.rollback()
        raise

    return True
