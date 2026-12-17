import logging
import os

from telegram import Update
from telegram.ext import Application, ContextTypes, TypeHandler

BOT_TOKEN = os.environ["BOT_TOKEN"]
TARGET_KEYWORD = os.getenv("TARGET_KEYWORD", "@ReportProtectionBot").casefold()

logging.basicConfig(
    format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    level=os.getenv("LOG_LEVEL", "INFO").upper(),
)
logger = logging.getLogger("channel-cleaner")


async def handle_update(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    # Only inspect channel posts. Ignore edited posts and all other update types.
    message = update.channel_post
    if message is None:
        return

    content = message.text or message.caption or ""
    if TARGET_KEYWORD not in content.casefold():
        return

    try:
        await message.delete()
        logger.info(
            "Deleted matching channel post: chat_id=%s message_id=%s",
            message.chat_id,
            message.message_id,
        )
    except Exception:
        logger.exception(
            "Could not delete matching post: chat_id=%s message_id=%s",
            message.chat_id,
            message.message_id,
        )


def main() -> None:
    app = Application.builder().token(BOT_TOKEN).build()
    app.add_handler(TypeHandler(Update, handle_update))

    logger.info("Keyword cleaner is starting.")
    app.run_polling(
        allowed_updates=["channel_post"],
        drop_pending_updates=True,
    )


if __name__ == "__main__":
    main()
