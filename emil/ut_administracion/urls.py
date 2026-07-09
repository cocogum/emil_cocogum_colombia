from __future__ import annotations

from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("control-cuentas/", views.control_cuentas, name="control-cuentas"),
    path("coordinacion-gestion-social/", views.coordinacion_gestion_social, name="coordinacion-gestion-social"),
    path("administracion-general/", views.administracion_general, name="administracion-general"),
]
