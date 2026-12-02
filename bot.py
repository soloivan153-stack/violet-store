
import os
import logging

from telegram import (
    Update,
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    WebAppInfo,
)
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes,
)

# ==============================
# НАСТРОЙКИ
# ==============================

BOT_TOKEN = os.getenv("BOT_TOKEN")

WEBAPP_URL = "https://soloivan153-stack.github.io/violet-store/"
WELCOME_IMAGE = "welcome.jpg"

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)

# ==============================
# ПРИВЕТСТВИЕ
# ==============================

async def start(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    text = (
        "👋 <b>Привет!</b>\n\n"
        "Добро пожаловать в <b>Violet Store!</b> 💙\n\n"
        "Твой магазин цифровых товаров и услуг.\n\n"
        "━━━━━━━━━━━━━━\n\n"
        "⚡ Быстрое оформление\n"
        "🛡️ Поддержка по заказам\n"
        "💎 Удобный каталог\n\n"
        "━━━━━━━━━━━━━━\n\n"
        "🚀 Нажми кнопку ниже, чтобы перейти в магазин!"
    )

    keyboard = InlineKeyboardMarkup([
        [
            InlineKeyboardButton(
                "🛒 Открыть магазин",
                web_app=WebAppInfo(url=WEBAPP_URL)
            )
        ]
    ])

    if os.path.isfile(WELCOME_IMAGE):
        with open(WELCOME_IMAGE, "rb") as photo:
            await update.message.reply_photo(
                photo=photo,
                caption=text,
                parse_mode="HTML",
                reply_markup=keyboard,
            )
    else:
        await update.message.reply_text(
            text,
            parse_mode="HTML",
            reply_markup=keyboard,
        )


# ==============================
# ПОМОЩЬ
# ==============================

async def help_command(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):
    await update.message.reply_text(
        "💙 <b>Violet Store — помощь</b>\n\n"
        "🛒 Открыть магазин — кнопка Mini App.\n"
        "📩 По вопросам заказов обратись в поддержку.",
        parse_mode="HTML",
    )


# ==============================
# ЗАПУСК
# ==============================

def main():
    if not BOT_TOKEN:
        raise RuntimeError(
            "Не задан BOT_TOKEN. Укажи токен через переменную окружения."
        )

    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))

    print("Violet Store запущен!")
    app.run_polling()


if __name__ == "__main__":
    main()
