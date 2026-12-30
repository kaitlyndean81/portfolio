from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class PublishingHistoryBase(BaseModel):
    status: str = Field(min_length=1, max_length=20)
    destination: str = Field(default="GitHub Pages", max_length=100)
    error_message: str | None = None


class PublishingHistoryCreate(PublishingHistoryBase):
    article_id: int


class PublishingHistoryResponse(PublishingHistoryBase):
    id: int
    article_id: int
    published_at: datetime | None = None
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)