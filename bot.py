import asyncio
import json
import logging
import os
from html import escape

from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import KeyboardButton, Message, ReplyKeyboardMarkup, WebAppInfo

BOT_TOKEN = os.environ["9065153023:AAFSnUQTDuA7lANXqFkmlyuO3Iqc_SJTrsc"]     # @BotFather bergan token
WEBAPP_URL = os.environ[" https://futaa7-art.github.io/calcflow-bott/"]   # index.html joylashgan HTTPS manzil

dp = Dispatcher()


def keyboard() -> ReplyKeyboardMarkup:
    # Natija botga qaytishi uchun aynan shu turdagi (reply) tugma kerak
    button = KeyboardButton(text="🧮 Kalkulyator", web_app=WebAppInfo(url=WEBAPP_URL))
    return ReplyKeyboardMarkup(keyboard=[[button]], resize_keyboard=True)


@dp.message(CommandStart())
async def start(message: Message) -> None:
    await message.answer(
        "Salom! Pastdagi tugma orqali kalkulyatorni oching.",
        reply_markup=keyboard(),
    )


@dp.message(F.web_app_data)
async def on_result(message: Message) -> None:
    try:
        data = json.loads(message.web_app_data.data)
        expression = escape(str(data["expression"])[:500])
        result = escape(str(data["result"])[:100])
    except (ValueError, KeyError, TypeError):
        await message.answer("Ma'lumotni o'qib bo'lmadi.")
        return
    await message.answer(
        f"<code>{expression} = {result}</code>",
        parse_mode="HTML",
        reply_markup=keyboard(),
    )


async def main() -> None:
    logging.basicConfig(level=logging.INFO)
    await dp.start_polling(Bot(BOT_TOKEN))


if __name__ == "__main__":
    asyncio.run(main())
