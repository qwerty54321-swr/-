from telegram import Update
from telegram.constants import ParseMode
from telegram.ext import ContextTypes

from services import ai_companion_reply


async def text_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    limiter = context.bot_data["limiter"]
    fmt = context.bot_data["fmt"]
    user_id = update.effective_user.id

    if not limiter.allow(user_id):
        await update.message.reply_text(fmt.warning("Rate limit: максимум 10 запросов/сек"), parse_mode=ParseMode.MARKDOWN_V2)
        return

    reply = ai_companion_reply(update.message.text)
    await update.message.reply_text(reply, parse_mode=ParseMode.MARKDOWN_V2)
    context.bot_data["db"].log_action(user_id, "chat")
