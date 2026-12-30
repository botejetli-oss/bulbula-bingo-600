import os
import logging
from telegram import Update
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes
)

TOKEN = os.environ.get("BOT_TOKEN")

logging.basicConfig(level=logging.INFO)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "🎉 Welcome to BULBULA BINGO 600!\n\n"
        "Welcome to our online Bingo game.\n\n"
        "Use /play to join the free game.\n"
        "Use /card to view your card.\n"
        "Use /help for instructions."
    )

async def play(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Welcome! Your free-play registration is ready."
    )

async def card(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Your Bingo card will appear when the game starts."
    )

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "BULBULA BINGO 600\n"
        "/start - Start bot\n"
        "/play - Join game\n"
        "/card - View card\n"
        "/help - Help"
    )

def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN is not configured")

    app = Application.builder().token(TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("play", play))
    app.add_handler(CommandHandler("card", card))
    app.add_handler(CommandHandler("help", help_command))

    print("Bulbula Bingo bot is running...")
    app.run_polling()

if __name__ == "__main__":
    main()
