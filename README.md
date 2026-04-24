# Friction Shield

Friction Shield is an Android-first SaaS product that introduces intentional behavioral friction for short-video overuse, impulse shopping, and passive screen-time drift.

## Repository Layout

- `android-app/`: Android app scaffold and implementation notes
- `backend/`: FastAPI MVP backend (auth, events, report, purchase analysis)
- `docs/`: API contract and architecture notes

## Product Documentation

- Full SRS: `docs/FRICTION_SHIELD_SRS.md`
- API Contract: `docs/API_CONTRACT.md`

## MVP Deliverables (Hackathon)

- Android app:
  - Detect Instagram/YouTube scrolling sessions via Accessibility Service
  - Trigger friction overlays at 10-minute and 20-minute thresholds
  - Intercept one shopping flow and run quick reflection prompt
  - Capture screenshot every 5 minutes (opt-in)
- Backend:
  - User registration and JWT login
  - Event ingestion API
  - Weekly summary report API
  - Purchase analysis endpoint (AI-backed when API key configured)

## Quick Start (Backend)

1. Open terminal in `backend/`
2. Create and activate virtual environment
3. Install dependencies: `pip install -r requirements.txt`
4. Copy `.env.example` to `.env` and update values
5. Run server: `uvicorn app.main:app --reload`

The API will be available at `http://127.0.0.1:8000` and docs at `http://127.0.0.1:8000/docs`.

## Next Steps

- Build Android service + overlay pipeline in `android-app/`
- Add Alembic migrations for production database management
- Add telemetry dashboards and trend analysis
