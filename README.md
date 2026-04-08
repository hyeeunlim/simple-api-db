# Task App

A simple task management REST API built with FastAPI.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
make install
```

## Usage

```bash
make dev
```

The API runs at http://localhost:8000. Swagger docs are available at http://localhost:8000/docs.

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/tasks` | List all tasks |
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
