import os
from telegram import InputFile, Update
from telegram.constants import ParseMode
from telegram.ext import ContextTypes

from keyboards.main import main_menu


async def start_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    settings = context.bot_data["settings"]
    if os.path.exists(settings.welcome_image_path):
        with open(settings.welcome_image_path, "rb") as fh:
            img = await context.bot.send_photo(update.effective_chat.id, InputFile(fh), caption="Выбери сервис👇")
            context.user_data["image_message_id"] = img.message_id

    menu = await update.effective_chat.send_message(
        "*Security Suite*\nВыберите направление:",
        reply_markup=main_menu(),
        parse_mode=ParseMode.MARKDOWN_V2,
    )
    context.user_data["menu_message_id"] = menu.message_id
