"""
Backend de autenticacion "MultiLogin" (app EMIL autoinstalable).
Ver cocogum_colombia/usuarios/backends.py: debe mantenerse equivalente.
"""
from __future__ import annotations

from django.db import DatabaseError
from django.db.models import Q

from .models import Usuario
from .schema_guard import SchemaInconsistencyError, ensure_usuario_schema


class MultiLoginBackend:
    """Autentica contra `Usuario` usando username, email o celular como
    identificador."""

    def authenticate(self, request, username=None, password=None, using: str = "default"):
        if not username or not password:
            return None

        ensure_usuario_schema(using=using)

        try:
            usuario = (
                Usuario.objects.using(using)
                .filter(Q(username=username) | Q(email=username) | Q(celular=username))
                .filter(is_active=True)
                .first()
            )
        except DatabaseError as exc:
            raise SchemaInconsistencyError(str(exc)) from exc

        if usuario is None:
            return None

        if not usuario.check_password(password):
            return None

        return usuario
