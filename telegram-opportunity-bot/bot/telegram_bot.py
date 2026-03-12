import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from telegram import Update
from telegram.ext import ApplicationBuilder, MessageHandler, filters, ContextTypes

from config import BOT_TOKEN
from utils.api_client import send_message_to_backend


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):

    user_message = update.message.text

    print("Received message:", user_message)

    # send message to backend
    result = send_message_to_backend(user_message)

    print("Backend response:", result)

    await update.message.reply_text(
        "✅ Message received and sent to backend"
    )


def main():

    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(MessageHandler(filters.TEXT, handle_message))

    print("Bot is running...")

    app.run_polling()


if __name__ == "__main__":
    main()