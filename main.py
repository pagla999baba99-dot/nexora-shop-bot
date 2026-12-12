import os
import logging
from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

TOKEN = os.getenv("BOT_TOKEN")
ADMIN_ID = int(os.getenv("ADMIN_ID", "0"))

logging.basicConfig(level=logging.INFO)

MAIN_MENU = [
    ["🛒 Buy", "💰 Deposit"],
    ["💵 Balance", "💲 Price"],
    ["👨‍💻 Support", "⚠️ Replacement"]
]

SHOP_MENU = [
    ["🔐 Proxy", "🌐 VPN Service"],
    ["🔑 License Keys", "📦 Digital Products"],
    ["👈 Go Back"]
]

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = ReplyKeyboardMarkup(
        MAIN_MENU, resize_keyboard=True
    )
    await update.message.reply_text(
        "👑 Welcome to NEXORA SHOP!\n\nChoose an option below:",
        reply_markup=keyboard
    )

async def menu(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = update.message.text

    if msg == "🛒 Buy":
        keyboard = ReplyKeyboardMarkup(
            SHOP_MENU, resize_keyboard=True
        )
        await update.message.reply_text(
            "🛍 Select a category:",
            reply_markup=keyboard
        )

    elif msg == "👈 Go Back":
        await start(update, context)

    elif msg == "💰 Deposit":
        await update.message.reply_text(
            "💳 Payment options will be configured by the admin."
        )

    elif msg == "💵 Balance":
        await update.message.reply_text(
            "💰 Your balance: 0 Stars"
        )

    elif msg == "💲 Price":
        await update.message.reply_text(
            "📋 Contact admin for product prices."
        )

    elif msg == "👨‍💻 Support":
        await update.message.reply_text(
            "👨‍💻 Contact our support team."
        )

    elif msg == "⚠️ Replacement":
        await update.message.reply_text(
            "📩 Send your order ID to request support."
        )

    else:
        await update.message.reply_text(
            "📦 This category is being configured."
        )

def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN is missing")

    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, menu)
    )
    app.run_polling()

if __name__ == "__main__":
    main()
