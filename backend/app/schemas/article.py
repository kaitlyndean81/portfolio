
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class ArticleBase(BaseModel):
    title: str = Field(default="Untitled", max_length=200)
    content: str = ""
    excerpt: str | None = None
    status: str = "draft"
    category_id: int | None = None
    tag_ids: list[int] = Field(default_factory=list)


class ArticleCreate(ArticleBase):
    pass


class ArticleUpdate(BaseModel):
    title: str | None = Field(default=None, max_length=200)
    content: str | None = None
    excerpt: str | None = None
    status: str | None = None
    category_id: int | None = None
    tag_ids: list[int] | None = None


class ArticleResponse(ArticleBase):
    id: int
    published_at: datetime | None = None
    deleted_at: datetime | None = None
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)
