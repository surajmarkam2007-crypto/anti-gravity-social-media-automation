from __future__ import annotations

from datetime import datetime

from sqlalchemy import DateTime, ForeignKey, Index, Integer, String, Text, func
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    pass


class TimestampMixin:
    created_at: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True,
        server_default=func.current_timestamp(),
    )
    updated_at: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True,
        server_default=func.current_timestamp(),
    )


class NewsStory(TimestampMixin, Base):
    __tablename__ = "news_stories"

    __table_args__ = (
        Index("idx_news_stories_source", "source_id"),
        Index("idx_news_stories_category", "category"),
        Index("idx_news_stories_status", "status"),
        Index("idx_news_stories_score", "ai_score"),
        Index("idx_news_stories_published", "published_at"),
        Index("idx_news_stories_hash", "article_hash"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    source_id: Mapped[int] = mapped_column(
        Integer,
        ForeignKey("news_sources.id", onupdate="CASCADE", ondelete="RESTRICT"),
        nullable=False,
    )
    title: Mapped[str] = mapped_column(Text, nullable=False)
    summary: Mapped[str] = mapped_column(Text, nullable=False)
    original_url: Mapped[str] = mapped_column(Text, nullable=False, unique=True)
    category: Mapped[str] = mapped_column(Text, nullable=False)
    language: Mapped[str | None] = mapped_column(Text, nullable=True, server_default="en")
    author: Mapped[str | None] = mapped_column(Text, nullable=True)
    published_at: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)
    discovered_at: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True,
        server_default=func.current_timestamp(),
    )
    ai_score: Mapped[int] = mapped_column(Integer, nullable=True, server_default="0")
    confidence_score: Mapped[int] = mapped_column(Integer, nullable=True, server_default="0")
    status: Mapped[str] = mapped_column(Text, nullable=True, server_default="approved")
    article_hash: Mapped[str] = mapped_column(Text, nullable=False, unique=True)
    keywords: Mapped[str | None] = mapped_column(Text, nullable=True)
    metadata_json: Mapped[str | None] = mapped_column(Text, nullable=True)

    source: Mapped["NewsSource"] = relationship("NewsSource", back_populates="stories")


class ArticleHash(Base):
    """Tracks article hashes to prevent duplicate processing."""

    __tablename__ = "article_hashes"

    __table_args__ = (Index("idx_article_hash", "article_hash"),)

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    article_hash: Mapped[str] = mapped_column(Text, nullable=False, unique=True)
    story_id: Mapped[int | None] = mapped_column(
        Integer,
        ForeignKey("news_stories.id", onupdate="CASCADE", ondelete="CASCADE"),
        nullable=True,
    )
    first_seen_at: Mapped[datetime | None] = mapped_column(
        DateTime,
        nullable=True,
        server_default=func.current_timestamp(),
    )

    story: Mapped["NewsStory"] = relationship("NewsStory")
