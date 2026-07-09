"""
Signals del modulo usuarios (app EMIL autoinstalable).
Ver cocogum_colombia/usuarios/signals.py: debe mantenerse equivalente.
"""
from __future__ import annotations

import logging

from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import Usuario

logger = logging.getLogger(__name__)


@receiver(post_save, sender=Usuario)
def usuario_creado(sender, instance: Usuario, created: bool, **kwargs) -> None:
    if created:
        logger.info(
            "Usuario creado: id=%s username=%s tipo_usuario=%s",
            instance.pk, instance.username, instance.tipo_usuario,
        )
