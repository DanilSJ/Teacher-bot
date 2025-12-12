import json
from datetime import datetime
from sqlalchemy import select, update
from app.database.models import async_session, User

async def set_user(telegram_id):
    async with async_session() as session:
        user = await session.scalar(select(User).where(User.telegram_id == telegram_id))

        if not user:
            session.add(User(telegram_id=telegram_id))
            await session.commit()
            return True
        return False


async def get_user(telegram_id):
    async with async_session() as session:
        user = await session.scalar(select(User).where(User.telegram_id == telegram_id))

        if user:
            return user.id
        return None

async def set_seller(telegram_id, seller_value, username, key):
    async with async_session() as session:
        existing_seller = await session.scalar(
            select(User).where(User.seller == seller_value)
        )
        if existing_seller:
            return False
        user = await session.scalar(select(User).where(User.telegram_id == telegram_id))

        if user:
            if not user.seller:
                user.seller = seller_value
                user.username = username
                user.key = key
                await session.commit()
                return True
            return False
        else:
            session.add(User(telegram_id=telegram_id, seller=seller_value))
            await session.commit()
            return True

async def get_seller(seller_value):
    async with async_session() as session:
        result = await session.scalars(
            select(User).where(User.seller == seller_value)
        )

        user = result.first()  # теперь await перед first

        if user:
            return {
                "id": user.id,
                "telegram_id": user.telegram_id,
                "username": user.username,
                "key": user.key,
            }

        return None