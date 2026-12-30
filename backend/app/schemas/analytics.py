from datetime import date

from pydantic import BaseModel, ConfigDict, Field


class AnalyticsBase(BaseModel):
    article_id: int | None = None
    recorded_date: date
    page_views: int = Field(default=0, ge=0)
    unique_visitors: int = Field(default=0, ge=0)
    referral_source: str | None = Field(default=None, max_length=255)
    country: str | None = Field(default=None, max_length=100)
    device_type: str | None = Field(default=None, max_length=50)


class AnalyticsCreate(AnalyticsBase):
    pass


class AnalyticsResponse(AnalyticsBase):
    id: int

    model_config = ConfigDict(from_attributes=True)