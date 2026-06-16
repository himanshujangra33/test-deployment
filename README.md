# Test-deployment

Simple FastAPI backend with a single `/ping` endpoint plus JWT-based auth scaffolding.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Create the environment file:

```
.env_33bf10ff-c6bc-4318-a3a1-aa48e353f40c
```

## Run

```bash
bash ./start.sh
```

## Environment Variables

- `DATABASE_URL` (default: postgresql+asyncpg://myuser:mypassword@localhost:5432/gen_be563a85ee)
- `SECRET_KEY`
- `ALGORITHM` (default: HS256)
- `ACCESS_TOKEN_EXPIRE_MINUTES` (default: 30)
- `PORT` (default: 48495)

## Endpoints

- `GET /health` — health check
- `GET /ping` — returns `PONG`
- `POST /api/v1/auth/register` — register user
- `POST /api/v1/auth/login` — login user
- `GET /api/v1/auth/me` — current user

## Tests

```bash
pytest tests/ -v --tb=short
```

## Docker

```bash
docker build -t test-deployment .
docker run -p 48495:48495 --env-file .env_33bf10ff-c6bc-4318-a3a1-aa48e353f40c test-deployment
```

## Project Tree

```
app/
  core/
  routers/
  database.py
  main.py
  models.py
  schemas.py
seed.py
start.sh
start.bat
```
