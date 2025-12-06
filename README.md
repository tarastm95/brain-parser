# Brain.com.ua Parser

Parse products from brain.com.ua and save to PostgreSQL.

## Setup

Copy `.env.example` to `.env` and configure if needed.

## Run

```bash
docker compose up -d
./run_scraper.sh
```

## API

- `GET /api/health/` - health check
- `GET /api/products/` - list products

## Clear database

```bash
docker compose exec web python manage.py shell -c "from api.models import Product; Product.objects.all().delete()"
```

## Stop

```bash
docker compose down
```

