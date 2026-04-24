import json
from datetime import datetime

import httpx

from app.core.config import settings
from app.schemas.purchase import PurchaseAnalysisRequest, PurchaseAnalysisResponse


def _fallback_analysis(payload: PurchaseAnalysisRequest) -> PurchaseAnalysisResponse:
    if payload.estimated_price >= 5000:
        risk = "high"
        action = "defer_72h"
        message = "High-ticket purchase. Wait 72 hours and re-check if it still feels necessary."
    elif payload.category.lower() in {"fashion", "beauty", "accessories"}:
        risk = "medium"
        action = "defer_72h"
        message = "This category often triggers impulse buying. Add a one-night pause before checkout."
    else:
        risk = "low"
        action = "buy_if_planned"
        message = "Low impulse signal detected. Proceed if this item was already planned."

    return PurchaseAnalysisResponse(risk_level=risk, suggested_action=action, message=message)


def _extract_json_block(raw_text: str) -> dict | None:
    start = raw_text.find("{")
    end = raw_text.rfind("}")
    if start == -1 or end == -1 or end <= start:
        return None
    try:
        return json.loads(raw_text[start : end + 1])
    except json.JSONDecodeError:
        return None


def analyze_purchase(payload: PurchaseAnalysisRequest) -> PurchaseAnalysisResponse:
    if not settings.claude_api_key:
        return _fallback_analysis(payload)

    prompt = (
        "You are a behavioral spending assistant. Return strict JSON with keys "
        "risk_level (low|medium|high), suggested_action (buy_if_planned|defer_72h|skip_now), "
        "message (max 160 chars). Context: "
        f"item={payload.item_name}, category={payload.category}, store={payload.store}, "
        f"price={payload.estimated_price} {payload.currency}, timestamp={datetime.utcnow().isoformat()}"
    )

    request_body = {
        "model": settings.claude_model,
        "max_tokens": 180,
        "messages": [{"role": "user", "content": prompt}],
    }

    headers = {
        "x-api-key": settings.claude_api_key,
        "anthropic-version": "2023-06-01",
        "content-type": "application/json",
    }

    try:
        response = httpx.post(
            "https://api.anthropic.com/v1/messages",
            json=request_body,
            headers=headers,
            timeout=20,
        )
        response.raise_for_status()
        data = response.json()
        text_blocks = [part.get("text", "") for part in data.get("content", []) if part.get("type") == "text"]
        parsed = _extract_json_block("\n".join(text_blocks))
        if not parsed:
            return _fallback_analysis(payload)

        return PurchaseAnalysisResponse(
            risk_level=parsed.get("risk_level", "medium"),
            suggested_action=parsed.get("suggested_action", "defer_72h"),
            message=parsed.get("message", "Pause for 72 hours and revisit the purchase."),
        )
    except (httpx.HTTPError, ValueError, TypeError):
        return _fallback_analysis(payload)
