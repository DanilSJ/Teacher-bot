import asyncio
from aiogram import Bot, Dispatcher
from app.handlers import router
from config import bot
from app.database.models import async_main

dp = Dispatcher()


async def main():
    await async_main()

    dp.include_router(router)

    # Запускаем polling
    await dp.start_polling(bot)


if __name__ == '__main__':
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print('Exit')
