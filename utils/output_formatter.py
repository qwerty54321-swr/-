from typing import Iterable


class OutputFormatter:
    @staticmethod
    def escape_md(text: str) -> str:
        chars = r"_[]()~`>#+-=|{}.!"
        for ch in chars:
            text = text.replace(ch, f"\\{ch}")
        return text

    def success(self, text: str) -> str:
        return f"🟢 *OK*\n`┌──────────────┐\n│ {self.escape_md(text)} │\n└──────────────┘`"

    def warning(self, text: str) -> str:
        return f"🟡 *Внимание*\n⚠️ {self.escape_md(text)}"

    def critical(self, text: str) -> str:
        return (
            "🔴 *Критично*\n"
            "```\n"
            "╔══════════════════════════════════╗\n"
            "║  ☠ КРИТИЧНАЯ УЯЗВИМОСТЬ         ║\n"
            "╚══════════════════════════════════╝\n"
            "```\n"
            f"{self.escape_md(text)}"
        )

    def table(self, data: Iterable[tuple[str, str]]) -> str:
        rows = ["┌──────────────────────┬──────────────────────┐"]
        for k, v in data:
            rows.append(f"│ {k[:20]:<20} │ {v[:20]:<20} │")
        rows.append("└──────────────────────┴──────────────────────┘")
        return "```\n" + "\n".join(rows) + "\n```"

    def report(self, title: str, findings: list[dict]) -> str:
        lines = [f"*{self.escape_md(title)}*", "`Progress: [=======>   ] 70%`", ""]
        for idx, f in enumerate(findings, start=1):
            lines.append(f"{idx}\\. {self.escape_md(f['name'])} \\- CVSS: *{f['cvss']}*")
            lines.append(f"   Риск: {self.escape_md(f['risk'])}")
            lines.append(f"   Рекомендация: {self.escape_md(f['fix'])}")
        lines.append("\n`ASCII Risk Graph: [###....]`")
        lines.append("\n_Подпись эксперта: SEC\\-AI v1_")
        return "\n".join(lines)
