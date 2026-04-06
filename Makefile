run:
	python bot.py

test:
	pytest -q

build:
	docker build -t secbot:local .

logs:
	tail -f logs/app.log

init-db:
	python scripts/init_db.py
