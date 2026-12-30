
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.category import Category
from app.schemas.category import CategoryCreate, CategoryUpdate


def create_category(
    db: Session,
    category_data: CategoryCreate,
) -> Category:
    category = Category(**category_data.model_dump())

    try:
        db.add(category)
        db.commit()
        db.refresh(category)
    except Exception:
        db.rollback()
        raise

    return category


def get_category(db: Session, category_id: int) -> Category | None:
    return db.get(Category, category_id)


def get_categories(
    db: Session,
    skip: int = 0,
    limit: int = 100,
) -> list[Category]:
    statement = (
        select(Category)
        .order_by(Category.name.asc())
        .offset(skip)
        .limit(limit)
    )

    return list(db.scalars(statement).all())


def update_category(
    db: Session,
    category_id: int,
    category_data: CategoryUpdate,
) -> Category | None:
    category = db.get(Category, category_id)

    if category is None:
        return None

    update_data = category_data.model_dump(exclude_unset=True)

    for field, value in update_data.items():
        setattr(category, field, value)

    try:
        db.commit()
        db.refresh(category)
    except Exception:
        db.rollback()
        raise

    return category


def delete_category(db: Session, category_id: int) -> bool:
    category = db.get(Category, category_id)

    if category is None:
        return False

    try:
        db.delete(category)
        db.commit()
    except Exception:
        db.rollback()
        raise

    return True
