"""Database models and initialization"""
from sqlalchemy import BigInteger, String, Integer, Text, Boolean, DateTime, ForeignKey
from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from datetime import datetime
from typing import List

from config import DATABASE_URL

# Convert sqlite:// to sqlite+aiosqlite://
if DATABASE_URL.startswith("sqlite://"):
    db_url = DATABASE_URL.replace("sqlite://", "sqlite+aiosqlite://")
elif DATABASE_URL.startswith("postgresql://"):
    db_url = DATABASE_URL.replace("postgresql://", "postgresql+asyncpg://")
else:
    db_url = DATABASE_URL

engine = create_async_engine(db_url, echo=False)
SessionLocal = async_sessionmaker(engine, class_=AsyncSession, expire_on_commit=False)


class Base(DeclarativeBase):
    pass


class Category(Base):
    __tablename__ = "categories"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    description: Mapped[str] = mapped_column(Text, nullable=True)
    emoji: Mapped[str] = mapped_column(String(10), default="📁")
    order: Mapped[int] = mapped_column(Integer, default=0)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    
    questions: Mapped[List["Question"]] = relationship(back_populates="category")


class Question(Base):
    __tablename__ = "questions"

    id: Mapped[int] = mapped_column(primary_key=True)
    category_id: Mapped[int] = mapped_column(ForeignKey("categories.id"))
    question: Mapped[str] = mapped_column(String(500))
    answer: Mapped[str] = mapped_column(Text)
    keywords: Mapped[str] = mapped_column(Text, nullable=True)  # Comma-separated keywords
    views: Mapped[int] = mapped_column(Integer, default=0)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    category: Mapped["Category"] = relationship(back_populates="questions")


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True)
    username: Mapped[str] = mapped_column(String(100), nullable=True)
    first_name: Mapped[str] = mapped_column(String(100), nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


class SearchLog(Base):
    __tablename__ = "search_logs"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(BigInteger)
    query: Mapped[str] = mapped_column(String(500))
    found: Mapped[bool] = mapped_column(Boolean, default=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


async def init_db():
    """Initialize database"""
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    
    # Add default data if empty
    async with SessionLocal() as session:
        from sqlalchemy import select
        result = await session.execute(select(Category))
        if not result.scalars().first():
            # Default categories
            general = Category(name="General", emoji="ℹ️", description="General questions", order=1)
            tech = Category(name="Technical", emoji="⚙️", description="Technical support", order=2)
            billing = Category(name="Billing", emoji="💳", description="Billing and payments", order=3)
            
            session.add_all([general, tech, billing])
            await session.flush()
            
            # Sample questions
            sample_questions = [
                Question(
                    category_id=general.id,
                    question="What is this bot?",
                    answer="This is an FAQ bot that helps you find answers to common questions. You can browse categories or search for specific topics.",
                    keywords="about,info,help"
                ),
                Question(
                    category_id=general.id,
                    question="How do I search for answers?",
                    answer="Just type your question or keywords, and I'll search through our knowledge base to find relevant answers.",
                    keywords="search,find,how to"
                ),
                Question(
                    category_id=tech.id,
                    question="How do I contact support?",
                    answer="You can contact our support team via email at support@example.com or through our website contact form.",
                    keywords="contact,support,help,email"
                ),
            ]
            
            session.add_all(sample_questions)
            await session.commit()


async def get_session() -> AsyncSession:
    """Get database session"""
    async with SessionLocal() as session:
        yield session
