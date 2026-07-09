from __future__ import annotations

from django.apps import AppConfig


class UsuariosConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "usuarios"
    verbose_name = "Usuarios y Autenticación"

    def ready(self):
        import usuarios.signals  # noqa
