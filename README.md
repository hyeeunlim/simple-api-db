# Task App

A simple task management REST API built with FastAPI and PostgreSQL.

## Setup

### 1. Start the database

```bash
docker compose up -d
```

### 2. Install dependencies

```bash
python -m venv .venv
source .venv/bin/activate
make install
```

### 3. Run the API

```bash
make dev
```

The API runs at http://localhost:8000. Swagger docs are available at http://localhost:8000/docs.

## Project Structure

```
app/
├── main.py            # FastAPI app setup
├── database.py        # DB engine and session
├── models/            # SQLAlchemy models
├── schemas/           # Pydantic request/response schemas
├── repositories/      # Data access layer
├── services/          # Business logic layer
└── routers/           # API route handlers
```

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/tasks` | List all tasks (filter: `?completed=true/false`) |
| GET | `/tasks/{id}` | Get a task by ID |
| POST | `/tasks` | Create a task |
| PUT | `/tasks/{id}` | Update a task |
| DELETE | `/tasks/{id}` | Delete a task |

## Development

```bash
make test      # run tests
make lint      # check code with ruff
make format    # format code with ruff
```
