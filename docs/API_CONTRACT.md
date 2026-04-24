# Friction Shield API Contract (MVP)

Base URL: `/api/v1`

## Auth

### POST `/auth/register`
Create a user account.

Request:
```json
{
  "email": "lead@example.com",
  "password": "strong-password",
  "full_name": "Team Lead"
}
```

Response:
```json
{
  "id": 1,
  "email": "lead@example.com",
  "full_name": "Team Lead",
  "subscription_tier": "free",
  "created_at": "2026-04-24T12:00:00Z"
}
```

### POST `/auth/login`
Login with email and password.

Request:
```json
{
  "email": "lead@example.com",
  "password": "strong-password"
}
```

Response:
```json
{
  "access_token": "<jwt>",
  "token_type": "bearer"
}
```

## Events

### POST `/events`
Create friction event.

Authorization: Bearer token

Request:
```json
{
  "event_type": "scroll_limit",
  "app_name": "Instagram",
  "friction_level": 2,
  "user_response": "dismissed"
}
```

## Reports

### GET `/report`
Returns 7-day behavioral summary for authenticated user.

Authorization: Bearer token

Response:
```json
{
  "week_start": "2026-04-17T00:00:00Z",
  "week_end": "2026-04-24T00:00:00Z",
  "friction_events_count": 12,
  "purchase_intercepts": 3,
  "purchases_deferred": 2,
  "estimated_time_saved_minutes": 24,
  "top_apps": [
    {"app_name": "Instagram", "events": 8}
  ],
  "ai_insight": "Strong late-night scroll tendency. Consider 11 PM hard lock."
}
```

## Purchase Analysis

### POST `/purchase/analyze`
Runs a quick reality-check analysis for an item.

Authorization: Bearer token

Request:
```json
{
  "item_name": "Wireless earbuds",
  "category": "electronics",
  "store": "Daraz",
  "estimated_price": 4990,
  "currency": "BDT"
}
```

Response:
```json
{
  "risk_level": "medium",
  "message": "Pause 72 hours. Electronics impulse drops significantly after one sleep cycle.",
  "suggested_action": "defer_72h"
}
```
