import asyncio

from telegram.ext import Application, CallbackQueryHandler, CommandHandler, MessageHandler, filters

from config import settings
from database import Database, Session
from handlers.admin import demo_report_handler, stats_handler
from handlers.callbacks import callback_handler
from handlers.errors import error_handler
from handlers.hibp import hibp_handler
from handlers.messages import text_handler
from handlers.start import start_handler
from logger import setup_logger
from utils.output_formatter import OutputFormatter
from utils.rate_limiter import RateLimiter


async def run() -> None:
    if not settings.bot_token:
        raise RuntimeError("Set TELEGRAM_BOT_TOKEN")

    logger = setup_logger(settings.log_dir)
    db = Database(settings.db_path)
    db.init()

    app = Application.builder().token(settings.bot_token).build()
    app.bot_data["settings"] = settings
    app.bot_data["db"] = db
    app.bot_data["logger"] = logger
    app.bot_data["limiter"] = RateLimiter(settings.requests_per_second)
    app.bot_data["fmt"] = OutputFormatter()
    app.bot_data["session_cls"] = Session

    app.add_handler(CommandHandler("start", start_handler))
    app.add_handler(CommandHandler("demo_report", demo_report_handler))
    app.add_handler(CommandHandler("stats", stats_handler))
    app.add_handler(CommandHandler("hibp", hibp_handler))
    app.add_handler(CallbackQueryHandler(callback_handler))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, text_handler))
    app.add_error_handler(error_handler)

    logger.info("bot_started")
    await app.initialize()
    await app.start()
    await app.updater.start_polling()
    await app.updater.idle()


if __name__ == "__main__":
    asyncio.run(run())
