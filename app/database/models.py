from sqlalchemy import BigInteger, String, Integer, DateTime, func, ForeignKey, Column, Text
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine, AsyncAttrs
from sqlalchemy import JSON

# Create the engine
engine = create_async_engine(url='sqlite+aiosqlite:///db.sqlite3')

# Session maker
async_session = async_sessionmaker(engine)


class Base(AsyncAttrs, DeclarativeBase):
    pass


class User(Base):
    __tablename__ = 'users'

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    telegram_id: Mapped[int] = mapped_column(BigInteger, unique=True, nullable=False)

    seller: Mapped[str] = mapped_column(nullable=True)
    buyer: Mapped[str] = mapped_column(nullable=True)
    username: Mapped[str] = mapped_column(nullable=True)
    key: Mapped[str] = mapped_column(nullable=True)


    created_at: Mapped[DateTime] = mapped_column(
        DateTime(timezone=True), default=func.now(), nullable=False
    )

async def async_main():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
