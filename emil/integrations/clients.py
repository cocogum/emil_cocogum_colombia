from __future__ import annotations

import requests
from django.conf import settings


def _post(url: str, payload: dict) -> dict:
    try:
        response = requests.post(url, json=payload, timeout=20)
        if response.status_code >= 400:
            return {"ok": False, "error": f"HTTP {response.status_code}: {response.text}"}
        return {"ok": True, "data": response.json() if response.content else {}}
    except Exception as exc:  # noqa: BLE001
        return {"ok": False, "error": str(exc)}


def enviar_a_emprodem(payload: dict) -> dict:
    base = (settings.EMPRODEM_API_URL or "").rstrip("/")
    if not base:
        return {"ok": False, "error": "EMPRODEM_API_URL no configurado"}
    return _post(f"{base}/api/emil/", payload)


def enviar_a_cocogum_colombia(payload: dict) -> dict:
    base = (settings.COCOGUM_COLOMBIA_API_URL or "").rstrip("/")
    if not base:
        return {"ok": False, "error": "COCOGUM_COLOMBIA_API_URL no configurado"}
    return _post(f"{base}/api/emil/api/evento-efam/", payload)


def enviar_a_cocogum_central(payload: dict) -> dict:
    base = (settings.COCOGUM_CENTRAL_API_URL or "").rstrip("/")
    if not base:
        return {"ok": False, "error": "COCOGUM_CENTRAL_API_URL no configurado"}
    return _post(f"{base}/api/emil/api/evento-efam/", payload)


def enviar_evento_efam_tiempo_real(payload: dict) -> dict:
    base = (settings.COCOGUM_COLOMBIA_API_URL or "").rstrip("/")
    if not base:
        return {"ok": False, "error": "COCOGUM_COLOMBIA_API_URL no configurado"}

    event_path = getattr(settings, "EMIL_REALTIME_EVENT_PATH", "/api/emil/api/evento-efam/").strip()
    if not event_path.startswith("/"):
        event_path = f"/{event_path}"
    api_key = (
        getattr(settings, "EMIL_REALTIME_API_KEY", "")
        or getattr(settings, "COCOGUM_CENTRAL_API_KEY", "")
        or getattr(settings, "COCOGUM_CENTRAL_API_TOKEN", "")
        or "dev-emil-realtime-key"
    )
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {api_key}",
    }
    try:
        response = requests.post(
            f"{base}{event_path}",
            json=payload,
            headers=headers,
            timeout=20,
        )
        if response.status_code >= 400:
            return {"ok": False, "error": f"HTTP {response.status_code}: {response.text}"}
        return {"ok": True, "data": response.json() if response.content else {}}
    except Exception as exc:  # noqa: BLE001
        return {"ok": False, "error": str(exc)}
