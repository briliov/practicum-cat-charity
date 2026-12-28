# QRKot — Charity Foundation API

<!-- TECH_STACK:START layout="inline" -->
<p>
  <a href="https://github.com/briliov?tab=repositories&topic=python"><img src="https://raw.githubusercontent.com/briliov/gh-readme-hub/master/assets/badges/python.svg" alt="PYTHON" vspace="4" hspace="3"></a>
  <a href="https://github.com/briliov?tab=repositories&topic=fastapi"><img src="https://raw.githubusercontent.com/briliov/gh-readme-hub/master/assets/badges/fastapi.svg" alt="FASTAPI" vspace="4" hspace="3"></a>
  <a href="https://github.com/briliov?tab=repositories&topic=pydantic"><img src="https://raw.githubusercontent.com/briliov/gh-readme-hub/master/assets/badges/pydantic.svg" alt="PYDANTIC" vspace="4" hspace="3"></a>
  <a href="https://github.com/briliov?tab=repositories&topic=pytest"><img src="https://raw.githubusercontent.com/briliov/gh-readme-hub/master/assets/badges/pytest.svg" alt="PYTEST" vspace="4" hspace="3"></a>
  <a href="https://github.com/briliov?tab=repositories&topic=jwt"><img src="https://raw.githubusercontent.com/briliov/gh-readme-hub/master/assets/badges/jwt.svg" alt="JWT" vspace="4" hspace="3"></a>
  <a href="https://github.com/briliov?tab=repositories&topic=sqlalchemy"><img src="https://raw.githubusercontent.com/briliov/gh-readme-hub/master/assets/badges/sqlalchemy.svg" alt="SQLALCHEMY" vspace="4" hspace="3"></a>
  <a href="https://github.com/briliov?tab=repositories&topic=alembic"><img src="https://raw.githubusercontent.com/briliov/gh-readme-hub/master/assets/badges/alembic.svg" alt="ALEMBIC" vspace="4" hspace="3"></a>
  <a href="https://github.com/briliov?tab=repositories&topic=sqlite"><img src="https://raw.githubusercontent.com/briliov/gh-readme-hub/master/assets/badges/sqlite.svg" alt="SQLITE" vspace="4" hspace="3"></a>
</p>
<!-- TECH_STACK:END -->

## About 

QRKot is an asynchronous REST API service for a cat charity foundation. The platform manages targeted fundraising projects, user accounts with JWT-based role permissions, and incoming donations with an automated **FIFO (First-In, First-Out)** investment distribution engine.

Whenever a new charity project is created or a new donation arrives, unallocated funds are automatically distributed across open projects in chronological order within a single atomic database transaction.

### Key Features

* **Charity Projects Management:** Public project listing for all visitors; project creation, partial updates, and deletion restricted to superusers with strict business validation rules.
* **Authentication & Role-Based Access:** JWT Bearer authentication via FastAPI Users (`/auth/jwt`, `/auth/register`, `/users` with user deletion disabled) and automatic first superuser creation on startup via `lifespan`.
* **Donations Processing:** Authenticated donations linked to `user_id` with automatic balance tracking (`full_amount` vs `invested_amount`), reduced user responses on `POST /donation/` and `GET /donation/my`, and full donation details for superusers on `GET /donation/`.
* **FIFO Investment Engine:** Automatically allocates available funds to the oldest open projects and closes entities once their target amount is reached.
* **Interactive API Docs:** Built-in Swagger UI (`/docs`) and ReDoc (`/redoc`) specifications.

## Author of the project

* **Egor Briliov** | Backend Developer
* **Telegram** | [@briliov](https://t.me/briliov)
* **GitHub:** [nexordon](https://github.com/briliov

---

## How to Install & Run

### Local Development Setup

#### Clone the repository

```bash
git clone https://github.com/briliov/cat-charity-2
cd cat-charity-2
```

#### Create and activate a virtual environment

```bash
python3.12 -m venv .venv
source .venv/bin/activate
```

#### Install dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

#### Configure environment variables

Create a `.env` file in the root directory:

```env
APP_TITLE=QRKot Cat Charity Foundation
APP_DESCRIPTION=Service for supporting cats!
DATABASE_URL=sqlite+aiosqlite:///./fastapi.db
SECRET=change-me-to-a-random-secret
FIRST_SUPERUSER_EMAIL=admin@example.com
FIRST_SUPERUSER_PASSWORD=change-me
```

#### Apply database migrations

```bash
alembic upgrade head
```

#### Launch the development server

```bash
uvicorn app.main:app --reload
```

#### Verify execution

Once running, the API and interactive documentation are available at:

* **Swagger UI:** `http://127.0.0.1:8000/docs`
* **ReDoc:** `http://127.0.0.1:8000/redoc`

## Testing & Code Quality

### Automated Test Suite

Run unit and integration tests using Pytest:

```bash
pytest
```

### Linter Check

Verify PEP 8 compliance with Flake8 and Ruff:

```bash
flake8
ruff check .
```

### API Functional Testing

Import the ready-to-use collection [`QRKot-1.postman_collection.json`](./postman_collection/QRKot-1.postman_collection.json) into **Postman** to run end-to-end endpoint checks. Detailed setup and execution instructions are available in the [Postman Collection Guide](./postman_collection/README.md).
