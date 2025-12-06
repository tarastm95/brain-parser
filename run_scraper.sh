#!/bin/bash
docker compose up -d && sleep 2
docker compose exec web python manage.py scrape_product "$@"
