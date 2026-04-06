from telegram import Update
from telegram.constants import ParseMode
from telegram.ext import ContextTypes


async def error_handler(update: object, context: ContextTypes.DEFAULT_TYPE) -> None:
    logger = context.bot_data.get("logger")
    if logger:
        logger.error("Unhandled error: %s", context.error)

    if isinstance(update, Update) and update.effective_message:
        await update.effective_message.reply_text(
            "🟡 Технические работы\\. Попробуйте чуть позже\\.",
            parse_mode=ParseMode.MARKDOWN_V2,
        )
