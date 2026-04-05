from telegram import Update
from telegram.constants import ParseMode
from telegram.ext import ContextTypes

from keyboards.main import back_main, library_pager, main_menu
from services import demo_findings, get_library_page, get_service_text
from utils.output_formatter import OutputFormatter


async def _safe_delete(context: ContextTypes.DEFAULT_TYPE, chat_id: int, msg_id: int | None) -> None:
    if not msg_id:
        return
    try:
        await context.bot.delete_message(chat_id, msg_id)
    except Exception:
        pass


async def callback_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    q = update.callback_query
    await q.answer()
    data = q.data
    user_id = update.effective_user.id
    db = context.bot_data["db"]
    fmt = context.bot_data["fmt"]

    await _safe_delete(context, q.message.chat_id, context.user_data.get("image_message_id"))

    if data == "nav:main":
        await q.edit_message_text("Главное меню:", reply_markup=main_menu())
        db.upsert_session(context.bot_data["session_cls"](user_id=user_id, path="main", selected_service=""))
        db.log_action(user_id, "main")
        return

    if data.startswith("svc:library:"):
        page = int(data.split(":")[-1])
        text, has_next = get_library_page(page)
        await q.edit_message_text(text, parse_mode=ParseMode.MARKDOWN_V2, reply_markup=library_pager(page, has_next))
        db.upsert_session(context.bot_data["session_cls"](user_id=user_id, path=f"library:{page}", selected_service="library"))
        db.log_action(user_id, "library")
        return

    if data == "cmd:demo_report":
        report = fmt.report("Demo Vulnerability Report", demo_findings())
        await q.edit_message_text(report, parse_mode=ParseMode.MARKDOWN_V2, reply_markup=back_main())
        db.log_action(user_id, "demo_report")
        return

    if data.startswith("svc:"):
        key = data.split(":", 1)[1]
        text = get_service_text(key)
        await q.edit_message_text(text, parse_mode=ParseMode.MARKDOWN_V2, reply_markup=back_main())
        db.upsert_session(context.bot_data["session_cls"](user_id=user_id, path=key, selected_service=key))
        db.log_action(user_id, key)
        return

    await q.edit_message_text(fmt.warning("Неизвестная команда"), parse_mode=ParseMode.MARKDOWN_V2)
