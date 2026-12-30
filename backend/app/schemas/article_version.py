from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class ArticleVersionBase(BaseModel):
    title: str = Field(max_length=200)
    content: str
    version_note: str | None = Field(default=None, max_length=255)


class ArticleVersionCreate(ArticleVersionBase):
    article_id: int


class ArticleVersionResponse(ArticleVersionBase):
    id: int
    article_id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)