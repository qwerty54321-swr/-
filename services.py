from dataclasses import dataclass


@dataclass(frozen=True)
class Service:
    key: str
    title: str
    body: str


SERVICES = {
    "osint": Service(
        "osint",
        "🔎 OSINT Intelligence",
        "Модули: name/email/mobile/IP/domain, утечки, WHOIS/DNS/ASN, риск-скоринг, рекомендации hardening. Проверка утечек: команда /hibp email@example.com.",
    ),
    "pentest": Service(
        "pentest",
        "🕶 Pentesting • WiFi • Web",
        "Этапы: Scope→Recon→Validate→Report. Покрытие OWASP Top 10, WiFi hardening, patch-gap.",
    ),
    "defense": Service(
        "defense",
        "🛡 Defense Center",
        "IR playbook, threat-modeling, detection engineering, SOC tuning. Offensive-сценарии недоступны.",
    ),
    "converter": Service(
        "converter",
        "📄 Converter",
        "PDF↔TXT, PNG/JPG→PDF, batch-режим, безопасная очистка временных файлов.",
    ),
    "bugbounty": Service(
        "bugbounty",
        "🎯 Bug Bounty Methodology",
        "Программы: HackerOne/Bugcrowd, recon-чеклист, triage, шаблон отчета и валидация impact.",
    ),
}

BOOKS = [
    ("The Web Application Hacker's Handbook", "Практика тестирования web-приложений."),
    ("Real-World Bug Hunting", "Методика поиска реальных багов."),
    ("Linux Basics for Hackers", "Linux-база и администрирование."),
    ("Practical Malware Analysis", "Анализ вредоносных образцов в лаборатории."),
    ("Blue Team Handbook", "Операционные практики blue-team."),
    ("Red Team Field Manual", "Справочник команд и техник."),
    ("Threat Modeling", "Проектирование безопасной архитектуры."),
    ("Serious Cryptography", "Современные крипто-подходы."),
    ("The Practice of Network Security Monitoring", "Мониторинг сети."),
    ("Applied Network Security Monitoring", "Практика NSM/SOC."),
    ("Kali Linux Revealed", "Официальный вводный гайд Kali Linux."),
]


def get_service_text(key: str) -> str:
    service = SERVICES.get(key)
    if not service:
        return "Раздел не найден\\."
    return f"*{service.title}*\n\n{service.body}"


def get_library_page(page: int, page_size: int = 4) -> tuple[str, bool]:
    start = page * page_size
    end = start + page_size
    chunk = BOOKS[start:end]
    has_next = end < len(BOOKS)
    lines = ["*📚 Библиотека знаний & Kali Linux*"]
    lines.append("Установка Kali, базовая настройка, nmap/wireshark/metasploit \\(только lab/обучение\\)\\.")
    for idx, (name, note) in enumerate(chunk, start=start + 1):
        lines.append(f"{idx}\\. *{name}* — {note}")
    lines.append("\nОфициальные ресурсы: kali\\.org, owasp\\.org, nist\\.gov")
    return "\n".join(lines), has_next


def ai_companion_reply(user_text: str) -> str:
    q = user_text.lower()
    blocked = ["hack", "phish", "ddos", "sqlmap target", "exploit"]
    if any(b in q for b in blocked):
        return "🟡 Я работаю только в defensive/legal режиме\\. Опишите задачу по защите системы\\."
    return "🟢 AI\\-сопровождение активно\\. Уточните актив, цель аудита и ограничения\\."


def demo_findings() -> list[dict]:
    return [
        {"name": "Exposed Admin Panel", "cvss": "8.2", "risk": "High", "fix": "Restrict by VPN + MFA"},
        {"name": "Outdated Dependency", "cvss": "6.5", "risk": "Medium", "fix": "Upgrade to patched version"},
        {"name": "Weak CSP Policy", "cvss": "5.4", "risk": "Medium", "fix": "Set strict CSP directives"},
    ]
