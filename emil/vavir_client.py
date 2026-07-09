"""
Cliente M2M generico hacia VAVIR (servicio independiente, ver
i:/cocogum/cocogum_central/services/vavir) para emitir VAVIR real (creditos)
cuando una operacion de esta app queda certificada/aprobada.

Este archivo es autocontenible y esta pensado para ser identico en cada app
COCOGUM que se entrega a una empresa (EMIL, EMPRODEM, EFAM...): solo depende
de `requests` (ya en requirements.txt) y de estas variables en settings/.env:

  VAVIR_SERVICE_URL                  (ej: http://127.0.0.1:8030 o https://vavir.cocogum.org)
  VAVIR_SERVICE_NUMERO_AFILIADO      (cuenta de servicio propia, no la de ningun afiliado)
  VAVIR_SERVICE_PASSWORD

Si copias este archivo a otra app, no necesitas cambiar nada aqui: solo
configura las 3 variables anteriores en el .env de esa app.
"""
from __future__ import annotations

import time
from decimal import Decimal
from typing import Union

import requests
from django.conf import settings

_token_cache = {"token": None, "expires_at": 0}


class VavirClientError(Exception):
    pass


def _vavir_setting(name: str, default: str = "") -> str:
    return getattr(settings, name, "") or default


def _obtener_token() -> str:
    now = time.time()
    if _token_cache["token"] and _token_cache["expires_at"] > now + 5:
        return _token_cache["token"]

    base_url = _vavir_setting("VAVIR_SERVICE_URL")
    numero_afiliado = _vavir_setting("VAVIR_SERVICE_NUMERO_AFILIADO")
    password = _vavir_setting("VAVIR_SERVICE_PASSWORD")
    if not base_url or not numero_afiliado or not password:
        raise VavirClientError(
            "Faltan VAVIR_SERVICE_URL/VAVIR_SERVICE_NUMERO_AFILIADO/VAVIR_SERVICE_PASSWORD en settings/.env"
        )

    resp = requests.post(
        f"{base_url}/auth/token",
        json={"numero_afiliado": numero_afiliado, "password": password},
        timeout=10,
    )
    if resp.status_code != 200:
        raise VavirClientError(f"Login VAVIR fallo ({resp.status_code}): {resp.text}")

    data = resp.json()
    _token_cache["token"] = data["access_token"]
    _token_cache["expires_at"] = now + int(data.get("expires_in", 300))
    return _token_cache["token"]


def emitir_vavir(
    cocogum_transaction_id: str,
    vendedor_afiliado: str,
    monto_cop: Union[Decimal, float, str],
    concepto: str,
) -> dict:
    """Llama a POST /m2m/acreditar en VAVIR con un movimiento ya certificado
    por esta app. Devuelve el JSON de respuesta de VAVIR.
    Lanza VavirClientError si algo falla.

    Firma generica e independiente del modelo de la app que la use: cada app
    arma estos 4 valores desde su propio objeto certificado (solicitud de
    costo de produccion, aporte de un miembro EFAM, etc.).
    """
    base_url = _vavir_setting("VAVIR_SERVICE_URL")
    if not base_url:
        raise VavirClientError("Falta VAVIR_SERVICE_URL en settings/.env")

    token = _obtener_token()
    payload = {
        "cocogum_transaction_id": cocogum_transaction_id,
        "vendedor_afiliado": vendedor_afiliado,
        "monto_cop": str(monto_cop),
        "concepto": concepto,
    }
    resp = requests.post(
        f"{base_url}/m2m/acreditar",
        json=payload,
        headers={"Authorization": f"Bearer {token}"},
        timeout=15,
    )
    if resp.status_code != 200:
        raise VavirClientError(f"Emision VAVIR fallo ({resp.status_code}): {resp.text}")

    return resp.json()


def consultar_wallet(numero_afiliado: str) -> dict:
    """Llama a GET /wallet/{numero_afiliado} en VAVIR. Devuelve el JSON con
    balance y transacciones recientes del afiliado. Lanza VavirClientError
    si algo falla."""
    base_url = _vavir_setting("VAVIR_SERVICE_URL")
    if not base_url:
        raise VavirClientError("Falta VAVIR_SERVICE_URL en settings/.env")

    token = _obtener_token()
    resp = requests.get(
        f"{base_url}/wallet/{numero_afiliado}",
        headers={"Authorization": f"Bearer {token}"},
        timeout=10,
    )
    if resp.status_code != 200:
        raise VavirClientError(f"Consulta de wallet fallo ({resp.status_code}): {resp.text}")

    return resp.json()
