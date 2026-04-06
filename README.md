# Security Services Bot (Production-Ready Skeleton)

## Features
- Модульная архитектура: `handlers/`, `keyboards/`, `utils/`, `config.py`, `logger.py`, `database.py`.
- 6 сервисов: OSINT, Pentesting/WiFi/Web, Defense, Converter, Literatura&Kali, Bug Bounty.
- Deep menu + pagination (для библиотеки книг).
- Session store + usage stats (SQLite, легко заменить на Postgres).
- Rate limiting: 10 rps/user.
- Error middleware без stacktrace в пользовательский чат.
- MarkdownV2 output + structured report `/demo_report`.
- Docker, docker-compose, Makefile.

## Quick start
```bash
cp .env.example .env
make init-db
make run
```

## Environment
- `TELEGRAM_BOT_TOKEN` — required
- `WELCOME_IMAGE_PATH` — path to start image
- `ADMIN_USERNAME` — username for `/stats`
- `DB_PATH` — sqlite file path
- `RATE_LIMIT_RPS` — default 10
- `HIBP_API_KEY` — API key from haveibeenpwned.com

## Docker
```bash
docker compose up --build
```

## HIBP integration
- Команда: `/hibp email@example.com`
- Проверяет утечки аккаунта через API haveibeenpwned.com \(v3\)

## Run tests
```bash
make test
```

## 15-point launch checklist
1. Set bot token in `.env`.
2. Add welcome image to `assets/leak_osint.png`.
3. Run `make init-db`.
4. Validate `make test` is green.
5. Check logs directory write permissions.
6. Enable log rotation retention policy.
7. Set `ADMIN_USERNAME`.
8. Validate `/start` and menu navigation.
9. Validate pagination in Literatura section.
10. Validate `/demo_report` output.
11. Validate `/stats` for admin only.
12. Verify rate limiting by burst messages.
13. Build Docker image.
14. Start full stack via compose.
15. Verify healthcheck status.
