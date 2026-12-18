# Restaurant Menu API

**A FastAPI backend that serves a 100-dish Indian restaurant menu across 11 categories: list every dish, filter by category, or fetch one item, with fully documented OpenAPI schemas.**

[![CI](https://github.com/koolgokul22/restaurant-menu-fast-api-backend/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/koolgokul22/restaurant-menu-fast-api-backend/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?logo=fastapi&logoColor=white)
![Pydantic](https://img.shields.io/badge/Pydantic_v2-E92063?logo=pydantic&logoColor=white)

## Features

- List all menu items, or filter by category (case-insensitive), with a total count
- Fetch a single item by ID
- Typed request and response models with Pydantic field validation (for example, price must be positive)
- Clear `404` errors for unknown categories or item IDs
- Rich OpenAPI docs: tags, summaries, examples and documented error responses

## Architecture

```mermaid
flowchart LR
    C["Client"] --> A["FastAPI app<br/>main.py"]
    A --> M["Pydantic models<br/>models.py"]
    A --> D[("Menu data<br/>data.py")]
```

## API

| Method | Path | Purpose |
|---|---|---|
| `GET` | `/` | Welcome and health check |
| `GET` | `/menu` | All items; add `?category=Dosa` to filter |
| `GET` | `/menu/{menu_item_id}` | One item by ID |

Example response for `GET /menu?category=Dosa`:

```json
{
  "status": "success",
  "message": "Menu Items with category Dosa sent successfully",
  "count": 10,
  "data": [
    { "id": 1, "name": "Masala Dosa", "description": "Crispy traditional Masala Dosa", "category": "Dosa", "price": 80.0, "isAvailable": true }
  ]
}
```

## Getting started

**Prerequisites:** Python 3.12+ (the models use the `type` alias syntax).

```bash
git clone https://github.com/koolgokul22/restaurant-menu-fast-api-backend.git
cd restaurant-menu-fast-api-backend
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload
```

Interactive docs: http://127.0.0.1:8000/docs

## Tests

```bash
pip install -r requirements-dev.txt
pytest
```

GitHub Actions runs the same tests on every push and pull request.

## Roadmap

- Create, update and delete endpoints
- Database storage
