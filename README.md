# The Next Dimension Studios

The Next Dimension Studios is a creative technology studio focused on building bold digital products, experiences, and monetization strategies.

## Overview

This repository serves as the foundation for the studio's initial product and engineering work. It is structured to support a clean FastAPI backend and future growth into larger applications, services, and tooling.

## Tech Stack

- Python 3.11+
- FastAPI
- Pydantic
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
└─ scripts/
   └─ seed_data.py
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

## Environment Variables

Copy `.env.example` to `.env` and customize as needed.

```bash
cp .env.example .env
```

## API Routes

- `GET /` — app metadata
- `GET /health` — health check
- `GET /api/v1/items` — list items
- `POST /api/v1/items` — create item
- `GET /api/v1/items/{item_id}` — get item
- `PUT /api/v1/items/{item_id}` — update item
- `DELETE /api/v1/items/{item_id}` — delete item

## License

This project currently does not specify a license. Add one when the project is ready for broader distribution.
