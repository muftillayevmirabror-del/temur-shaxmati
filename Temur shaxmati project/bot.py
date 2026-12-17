import asyncio
import json
import logging
import os

from aiogram import Bot, Dispatcher, F, Router, types
from aiogram.filters import Command, CommandStart
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup, WebAppInfo

BOT_TOKEN = os.getenv("BOT_TOKEN", "SIZNING_BOT_TOKENINGIZNI_SHU_YERGA_QOYING")
WEB_APP_URL = os.getenv(
    "WEB_APP_URL",
    "https://muftillayevmirabror-del.github.io/temur-shaxmati/Temur%20shaxmati%20project/index.html",
)
PHOTO_URL = os.getenv(
    "PHOTO_URL",
    "https://images.stockcake.com/public/2/4/e/24cbb488-9f1f-493b-b7e5-3594ecf611f5/timeless-games-scene-stockcake.jpg",
)
ADMIN_USERNAME = "mirabror321"

logging.basicConfig(level=logging.INFO)
bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()
news_router = Router()


def webapp_keyboard(button_text: str) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text=button_text,
                    web_app=WebAppInfo(url=WEB_APP_URL),
                )
            ]
        ]
    )


@news_router.message(Command("news"))
async def cmd_news(message: types.Message):
    username = (message.from_user.username or "").strip().lstrip("@").lower()
    if username != ADMIN_USERNAME.lstrip("@").lower():
        await message.answer("Bu buyruq faqat admin uchun.")
        return

    parts = (message.text or "").split(maxsplit=1)
    if len(parts) < 2 or not parts[1].strip():
        await message.answer(
            "Foydalanish:\n<code>/news Yangilik matni shu yerda</code>",
            parse_mode="HTML",
        )
        return

    news_text = parts[1].strip()
    await message.answer(f"<b>Yangilik:</b>\n\n{news_text}", parse_mode="HTML")


@news_router.message(F.web_app_data)
async def handle_webapp_data(message: types.Message):
    raw_data = message.web_app_data.data
    try:
        payload = json.loads(raw_data)
        if payload.get("action") == "join_secret_room":
            promo = payload.get("promo", "")
            await message.answer(
                f"Siz <b>{promo}</b> maxfiy xonasiga kirdingiz.",
                parse_mode="HTML",
            )
            return

        result = payload.get("result", "Natija")
        score = payload.get("score", 0)
        await message.answer(
            f"<b>Temur Shaxmati natijasi qabul qilindi!</b>\n"
            f"Holat: <b>{result}</b>\n"
            f"Ball: <b>{score}</b>",
            parse_mode="HTML",
        )
    except json.JSONDecodeError:
        await message.answer(f"Mini App’dan xabar keldi: {raw_data}")


dp.include_router(news_router)


@dp.message(CommandStart())
async def cmd_start(message: types.Message):
    username = (message.from_user.username or "").strip()
    full_name = message.from_user.full_name or "Foydalanuvchi"
    is_admin = username.lower() == ADMIN_USERNAME.lower()
    user_tag = f"@{username}" if username else full_name

    if is_admin:
        caption = (
            f"Assalomu alaykum, <b>{full_name}</b> ({user_tag})!\n\n"
            "<b>TEMUR SHAXMATI</b> — Admin panel faol.\n"
            "Promo-kodlar va o‘yinni boshqarish uchun quyidagi tugmani bosing:"
        )
        btn_text = "ADMIN PANEL / SHAXMATNI OCHISH"
    else:
        caption = (
            f"Assalomu alaykum, <b>{full_name}</b> ({user_tag})!\n\n"
            "<b>TEMUR SHAXMATI</b> platformasiga xush kelibsiz.\n"
            "O‘yinni boshlash uchun quyidagi tugmani bosing:"
        )
        btn_text = "TEMUR SHAXMATINI OCHISH"

    try:
        await message.answer_photo(
            photo=PHOTO_URL,
            caption=caption,
            reply_markup=webapp_keyboard(btn_text),
            parse_mode="HTML",
        )
    except Exception:
        await message.answer(
            text=caption,
            reply_markup=webapp_keyboard(btn_text),
            parse_mode="HTML",
        )


async def main():
    while True:
        try:
            await dp.start_polling(bot)
        except Exception as e:
            logging.exception("Polling xatosi, 5 soniyadan keyin qayta uriniladi: %s", e)
            await asyncio.sleep(5)

requirements.txt
    aiogram>=3.0.0
if __name__ == "__main__":
    asyncio.run(main())
    