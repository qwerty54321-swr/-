import re
from typing import Any

try:
    from telegram import Update
    from telegram.constants import ParseMode
    from telegram.ext import ContextTypes
except Exception:  # pragma: no cover
    Update = Any  # type: ignore

    class ParseMode:  # type: ignore
        MARKDOWN_V2 = "MarkdownV2"

    class _C:  # type: ignore
        DEFAULT_TYPE = Any

    ContextTypes = _C  # type: ignore

from utils.hibp import HIBPClient

EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def _render_breaches(account: str, breaches: list[dict]) -> str:
    if not breaches:
        return f"🟢 Для `{account}` утечки в HIBP не найдены\\."

    lines = [f"🔴 Для `{account}` найдено *{len(breaches)}* утечек:"]
    for b in breaches[:8]:
        name = str(b.get("Name", "Unknown")).replace("-", "\\\\-")
        date = str(b.get("BreachDate", "n/a"))
        pwn_count = b.get("PwnCount", "?")
        lines.append(f"• *{name}* \\({date}\\) — records: `{pwn_count}`")
    if len(breaches) > 8:
        lines.append(f"… и еще {len(breaches) - 8}")
    lines.append("\\nРекомендации: сменить пароль, включить MFA, проверить reuse\\.")
    return "\n".join(lines)


async def hibp_handler(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    fmt = context.bot_data["fmt"]
    db = context.bot_data["db"]

    if not context.args:
        await update.message.reply_text(
            "Использование: `/hibp email@example.com`",
            parse_mode=ParseMode.MARKDOWN_V2,
        )
        return

    account = context.args[0].strip().lower()
    if not EMAIL_RE.match(account):
        await update.message.reply_text(fmt.warning("Укажите корректный email"), parse_mode=ParseMode.MARKDOWN_V2)
        return

    try:
        settings = context.bot_data["settings"]
        client = HIBPClient(api_key=settings.hibp_api_key)
        result = await client.check_account(account)
        await update.message.reply_text(_render_breaches(result.account, result.breaches), parse_mode=ParseMode.MARKDOWN_V2)
        db.log_action(update.effective_user.id, "hibp_check")
    except RuntimeError as exc:
        await update.message.reply_text(fmt.warning(str(exc)), parse_mode=ParseMode.MARKDOWN_V2)
