try:
    from telegram import InlineKeyboardButton, InlineKeyboardMarkup
except Exception:  # pragma: no cover
    class InlineKeyboardButton:  # type: ignore
        def __init__(self, text: str, callback_data: str):
            self.text = text
            self.callback_data = callback_data

    class InlineKeyboardMarkup:  # type: ignore
        def __init__(self, inline_keyboard):
            self.inline_keyboard = inline_keyboard


def main_menu() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        [
            [InlineKeyboardButton("🔎 OSINT", callback_data="svc:osint")],
            [InlineKeyboardButton("🕶 Pentesting/WiFi/Web", callback_data="svc:pentest")],
            [InlineKeyboardButton("🛡 Defense Center", callback_data="svc:defense")],
            [InlineKeyboardButton("📄 Converter", callback_data="svc:converter")],
            [InlineKeyboardButton("📚 Literatura & Kali", callback_data="svc:library:0")],
            [InlineKeyboardButton("🎯 Bug Bounty", callback_data="svc:bugbounty")],
        ]
    )


def back_main() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup([[InlineKeyboardButton("⬅️ Назад", callback_data="nav:main")]])


def library_pager(page: int, has_next: bool) -> InlineKeyboardMarkup:
    row = []
    if page > 0:
        row.append(InlineKeyboardButton("⬅️", callback_data=f"svc:library:{page-1}"))
    if has_next:
        row.append(InlineKeyboardButton("➡️", callback_data=f"svc:library:{page+1}"))
    rows = [row] if row else []
    rows.append([InlineKeyboardButton("⬅️ Назад", callback_data="nav:main")])
    return InlineKeyboardMarkup(rows)
