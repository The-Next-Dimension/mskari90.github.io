# The Next Dimension Studios

The Next Dimension Studios is a creative technology studio building bold digital products, experiences, and monetization strategies for modern brands and ventures.

We combine product thinking, engineering execution, and digital storytelling to create experiences that feel premium, useful, and commercially viable.

## Mission

To help ideas move from concept to launch through product design, application development, and strategic digital execution.

## What We Build

- Digital products and MVPs
- Web applications and APIs
- Internal tools and operational systems
- Brand experiences and customer-facing interfaces
- Growth and monetization strategies for digital businesses

## Tech Stack

- Python 3.11+
- FastAPI
- Pydantic
- Uvicorn
- Pytest

## Repository Focus

This repository serves as the foundation for the studio’s initial product and engineering work. It is structured to support a clean backend architecture, rapid experimentation, and future expansion into larger systems and product lines.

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
└─ .venv/ (local environment)
```

## Quick Start

### Windows

```bat
start_windows.bat
```

### Manual Setup

```bash
python -m venv .venv
source .venv/bin/activate  # Linux/macOS
# or .venv\Scripts\activate on Windows
pip install -r requirements.txt
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Then visit:

- http://localhost:8000/
- http://localhost:8000/docs

## Environment Configuration

Copy `.env.example` to `.env` and adjust the values for your local environment:

```bash
cp .env.example .env
```

Example:

```dotenv
APP_NAME="The Next Dimension Studios"
ENVIRONMENT="development"
DEBUG=true
```

## API Overview

- `GET /` — application metadata
- `GET /health` — health check
- `GET /api/v1/items` — list items
- `POST /api/v1/items` — create item
- `GET /api/v1/items/{item_id}` — retrieve a single item
- `PUT /api/v1/items/{item_id}` — update an item
- `DELETE /api/v1/items/{item_id}` — delete an item

## Testing

```bash
pytest
```

## License

This project does not currently include a license. Add one when the project is ready for public release or broader distribution.

## Contact

For collaboration, product work, or technical partnerships, reach out through the project owner and repository maintainers.
