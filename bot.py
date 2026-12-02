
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

BOT_TOKEN = os.getenv("BOT_TOKEN")
WEBAPP_URL = os.getenv(
    "WEBAPP_URL",
    "https://soloivan153-stack.github.io/violet-store/"
)
WEBHOOK_SECRET = os.getenv("WEBHOOK_SECRET")
RENDER_HOST = os.getenv("RENDER_EXTERNAL_HOSTNAME")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
WELCOME_IMAGE = os.path.join(BASE_DIR, "welcome.jpg")

logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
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


async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "💙 <b>Violet Store — помощь</b>\n\n"
        "🛒 Открыть магазин — кнопка Mini App.\n"
        "📩 По вопросам заказов обратись в поддержку.",
        parse_mode="HTML",
    )


def main():
    if not BOT_TOKEN:
        raise RuntimeError("Не задан BOT_TOKEN")

    if not WEBHOOK_SECRET:
        raise RuntimeError("Не задан WEBHOOK_SECRET")

    if not RENDER_HOST:
        raise RuntimeError("Не найден RENDER_EXTERNAL_HOSTNAME")

    app = Application.builder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("help", help_command))

    print("Violet Store запускается через webhook...")

    app.run_webhook(
        listen="0.0.0.0",
        port=int(os.environ.get("PORT", "10000")),
        url_path=WEBHOOK_SECRET,
        webhook_url=f"https://{RENDER_HOST}/{WEBHOOK_SECRET}",
        secret_token=WEBHOOK_SECRET,
        allowed_updates=Update.ALL_TYPES,
    )


if __name__ == "__main__":
    main()
