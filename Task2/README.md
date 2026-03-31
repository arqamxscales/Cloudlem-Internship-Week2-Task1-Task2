# Task 2 - Multi-container App with Docker Compose

This task demonstrates Docker Compose using a Flask app + Redis.

## Start services

```bash
docker compose up --build
```

## Validate

- Home: http://localhost:5000
- Counter endpoint: http://localhost:5000/hits

Every refresh on `/hits` increments a Redis-backed counter.

## Stop services

```bash
docker compose down
```

To remove volumes too:

```bash
docker compose down -v
```
