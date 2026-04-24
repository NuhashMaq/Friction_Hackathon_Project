# Backend - Friction Shield

FastAPI backend for auth, friction event ingestion, weekly reporting, and purchase analysis.

## Endpoints

- `POST /api/v1/auth/register`
- `POST /api/v1/auth/login`
- `POST /api/v1/events`
- `GET /api/v1/events`
- `GET /api/v1/report`
- `POST /api/v1/purchase/analyze`
- `POST /api/v1/purchase/intercepts`

## Local Run

1. `python -m venv .venv`
2. `.venv\\Scripts\\activate`
3. `pip install -r requirements.txt`
4. `copy .env.example .env`
5. `uvicorn app.main:app --reload`

Open API docs at `http://127.0.0.1:8000/docs`.
