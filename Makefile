
up:
	docker compose up --build --abort-on-container-exit
test:
	docker compose run --rm tests
down:
	docker compose down -v
