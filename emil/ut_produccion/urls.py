from __future__ import annotations

from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("coordinacion/", views.coordinacion, name="coordinacion"),
    path("recursos-humanos/", views.recursos_humanos, name="recursos-humanos"),
    path("proyectos-id/", views.proyectos_id, name="proyectos-id"),
]
