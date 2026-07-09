"""
Guardia de consistencia de esquema para el modulo usuarios (app EMIL
autoinstalable). Ver cocogum_colombia/usuarios/schema_guard.py.
"""
from __future__ import annotations

from django.db import connections


class SchemaInconsistencyError(Exception):
    """La BD destino no tiene el esquema esperado para `usuarios`."""


def ensure_usuario_schema(using: str = "default") -> None:
    connection = connections[using]
    try:
        table_names = connection.introspection.table_names()
    except Exception as exc:  # pragma: no cover - error de conexion, no de esquema
        raise SchemaInconsistencyError(str(exc)) from exc

    if "usuarios_usuario" not in table_names:
        raise SchemaInconsistencyError(
            f"La tabla 'usuarios_usuario' no existe en la conexion '{using}'. "
            "Falta ejecutar migraciones (python manage.py migrate)."
        )
