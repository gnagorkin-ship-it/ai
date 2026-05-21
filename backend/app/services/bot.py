"""Minimal aiogram bot entrypoint for MVP auth + Mini App launch."""

import asyncio
import os

from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("TELEGRAM_BOT_TOKEN", "")


dp = Dispatcher()


@dp.message(CommandStart())
async def start_cmd(message: Message) -> None:
    await message.answer(
        "Welcome to ShadowTalk MVP! Use Mini App to post anonymously and start chats."
    )


async def main() -> None:
    if not TOKEN:
        raise RuntimeError("TELEGRAM_BOT_TOKEN is not set")
    bot = Bot(TOKEN)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
