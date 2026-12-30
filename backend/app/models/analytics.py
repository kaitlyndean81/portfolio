from datetime import date

from sqlalchemy import Date, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from app.database.connection import Base


class Analytics(Base):
    __tablename__ = "analytics"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)

    article_id: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True,
        index=True,
    )

    recorded_date: Mapped[date] = mapped_column(
        Date,
        nullable=False,
        index=True,
    )

    page_views: Mapped[int] = mapped_column(
        Integer,
        default=0,
        nullable=False,
    )

    unique_visitors: Mapped[int] = mapped_column(
        Integer,
        default=0,
        nullable=False,
    )

    referral_source: Mapped[str | None] = mapped_column(
        String(255),
        nullable=True,
    )

    country: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True,
    )

    device_type: Mapped[str | None] = mapped_column(
        String(50),
        nullable=True,
    )