.PHONY: up down down-v build validate

up:
	docker compose up -d --build

down:
	docker compose down

down-v:
	docker compose down -v

build:
	docker compose build

validate:
	bash ci/validate.sh
	@if command -v pytest >/dev/null 2>&1; then pytest tests/ -q; else echo "pytest não instalado; apenas compile-check (ci/validate.sh) rodou."; fi
