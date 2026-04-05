from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.constants import ParseMode
from telegram.ext import ContextTypes


async def demo_report_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    kb = InlineKeyboardMarkup([[InlineKeyboardButton("Открыть демо-отчет", callback_data="cmd:demo_report")]])
    await update.message.reply_text("Готово\\. Нажмите кнопку для генерации demo report\\.", reply_markup=kb, parse_mode=ParseMode.MARKDOWN_V2)


async def stats_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    settings = context.bot_data["settings"]
    if settings.admin_username and update.effective_user.username != settings.admin_username.lstrip("@"):
        await update.message.reply_text("Доступ запрещен")
        return

    users, top = context.bot_data["db"].summary()
    top_text = "\n".join([f"- {action}: {count}" for action, count in top]) or "нет данных"
    await update.message.reply_text(
        f"*Admin stats*\nUsers: {users}\nTop actions:\n{top_text}",
        parse_mode=ParseMode.MARKDOWN_V2,
    )
