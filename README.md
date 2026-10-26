# The Next Dimension Studios

The Next Dimension Studios is a creative technology studio focused on building bold digital products, experiences, and monetization strategies.

## Overview

This repository acts as the foundation for the studio's initial product and engineering work. It provides a clean FastAPI backend structure that can evolve into broader applications, internal tooling, and future digital products.

The project includes:

- A lightweight FastAPI application
- Environment-based configuration
- Basic CRUD support for sample items
- Health and metadata endpoints
- A test suite for core routes and behavior

## Tech Stack

- Python 3.11+
- FastAPI
- Pydantic
- Pydantic Settings
- Uvicorn
- Pytest

## Project Structure

```text
The-Next-Dimension-Studios/
├─ .env.example
├─ .gitignore
├─ README.md
├─ requirements.txt
├─ start_windows.bat
├─ app/
│  ├─ __init__.py
│  ├─ main.py
│  ├─ config.py
│  ├─ database.py
│  ├─ deps.py
│  ├─ api/
│  │  ├─ __init__.py
│  │  ├─ deps.py
│  │  └─ v1/
│  │     ├─ __init__.py
│  │     ├─ router.py
│  │     └─ routes/
│  │        ├─ __init__.py
│  │        ├─ health.py
│  │        └─ items.py
│  ├─ core/
│  │  ├─ __init__.py
│  │  ├─ logging.py
│  │  └─ security.py
│  ├─ models/
│  │  ├─ __init__.py
│  │  └─ item.py
│  ├─ schemas/
│  │  ├─ __init__.py
│  │  └─ item.py
│  ├─ services/
│  │  ├─ __init__.py
│  │  └─ item_service.py
│  └─ tests/
│     └─ __init__.py
├─ tests/
│  ├─ __init__.py
│  ├─ test_health.py
│  └─ test_items.py
├─ scripts/
│  └─ seed_data.py
└─ .venv/ (local environment, not committed)
```

## Quick Start

### Windows

```bat
start_windows.bat
```

### Manual setup

```bash
python -m venv .venv
source .venv/bin/activate  # Linux/macOS
# or .venv\Scripts\activate on Windows
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Then open:

- http://localhost:8000/
- http://localhost:8000/docs

## Environment Variables

Copy `.env.example` to `.env` and customize the values for your local environment:

```bash
cp .env.example .env
```

Example values:

```dotenv
APP_NAME="The Next Dimension Studios"
ENVIRONMENT="development"
DEBUG=true
```

## API Routes

- `GET /` — application metadata
- `GET /health` — healthcheck endpoint
- `GET /api/v1/items` — list items
- `POST /api/v1/items` — create item
- `GET /api/v1/items/{item_id}` — fetch a single item
- `PUT /api/v1/items/{item_id}` — update an item
- `DELETE /api/v1/items/{item_id}` — delete an item

## Testing

Run the project tests with:

```bash
pytest
```

## License

This project does not currently include a license. Add one when the project is ready for broader distribution or public release.
