import os
import asyncio
from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from dotenv import load_dotenv

from app3.handlers import router

async def main():
    load_dotenv()
    bot = Bot(token=os.getenv('TOKEN'), default=DefaultBotProperties())
    dp = Dispatcher()
    dp.include_router(router)

    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Бот остановлен.")

# обучение sqlite пайтон https://youtu.be/bmQPy89IZNk?si=5Zh0GNiUOIi6j4-0
# посмотреть