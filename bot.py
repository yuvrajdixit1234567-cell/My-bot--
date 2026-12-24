import os
import time
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, MessageHandler, filters

TOKEN = os.environ.get("BOT_TOKEN")
REPLY_TEXT = (
    "Hello! Thanks for messaging.\n"
    "My owner is now resting. Whenever he comes back, he will reply to you."
)

COOLDOWN = 6 * 60 * 60  # 6 hours per chat
last_replied = {}


async def on_business_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = update.business_message
    if not msg or not msg.business_connection_id:
        return

    chat_id = msg.chat_id
    now = time.time()

    if chat_id in last_replied and (now - last_replied[chat_id]) < COOLDOWN:
        return

    last_replied[chat_id] = now
    await context.bot.send_message(
        chat_id=chat_id,
        text=REPLY_TEXT,
        business_connection_id=msg.business_connection_id,
    )


def main():
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(MessageHandler(filters.UpdateType.BUSINESS_MESSAGE, on_business_message))
    print("Chat Automation bot is running...")
    app.run_polling()


if __name__ == "__main__":
    main()
