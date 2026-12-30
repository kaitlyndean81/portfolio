
from fastapi import APIRouter, Depends, HTTPException, Query, Response, status
from sqlalchemy.orm import Session

from app.database.dependencies import get_db
from app.models.tag import Tag
from app.schemas.tag import TagCreate, TagResponse, TagUpdate
from app.services.tag_service import (
    create_tag,
    delete_tag,
    get_tag,
    get_tags,
    update_tag,
)

router = APIRouter(
    prefix="/tags",
    tags=["Tags"],
)


def tag_to_response(tag: Tag) -> TagResponse:
    return TagResponse(
        id=tag.id,
        name=tag.name,
    )

@router.post(
    "/",
    response_model=TagResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_tag_endpoint(
    tag_data: TagCreate,
    db: Session = Depends(get_db),
):
    tag = create_tag(db, tag_data)
    return tag_to_response(tag)


@router.get(
    "/",
    response_model=list[TagResponse],
)
def get_tags_endpoint(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=100, ge=1, le=100),
    db: Session = Depends(get_db),
):
    tags = get_tags(db, skip=skip, limit=limit)
    return [tag_to_response(tag) for tag in tags]


@router.get(
    "/{tag_id}",
    response_model=TagResponse,
)
def get_tag_endpoint(
    tag_id: int,
    db: Session = Depends(get_db),
):
    tag = get_tag(db, tag_id)

    if tag is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tag not found.",
        )

    return tag_to_response(tag)


@router.patch(
    "/{tag_id}",
    response_model=TagResponse,
)
def update_tag_endpoint(
    tag_id: int,
    tag_data: TagUpdate,
    db: Session = Depends(get_db),
):
    tag = update_tag(db, tag_id, tag_data)

    if tag is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tag not found.",
        )

    return tag_to_response(tag)


@router.delete(
    "/{tag_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
def delete_tag_endpoint(
    tag_id: int,
    db: Session = Depends(get_db),
):
    deleted = delete_tag(db, tag_id)

    if not deleted:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Tag not found.",
        )

    return Response(status_code=status.HTTP_204_NO_CONTENT)
