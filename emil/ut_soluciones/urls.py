from __future__ import annotations

from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("umss/", views.umss, name="umss"),
    path("coordinacion-soluciones/", views.coordinacion_soluciones, name="coordinacion-soluciones"),
    path("centro-soluciones/", views.centro_soluciones, name="centro-soluciones"),
    path("comercial/plan-neurona/", views.plan_neurona, name="plan-neurona"),
    path("comercial/plan-neurona/asesores/", views.plan_neurona_asesores, name="plan-neurona-asesores"),
    path("comercial/plan-neurona/productores/", views.plan_neurona_productores, name="plan-neurona-productores"),
    path("comercial/plan-neurona/productos/", views.plan_neurona_productos, name="plan-neurona-productos"),
    # Categorías Tienda Virtual
    path("comercial/tienda/<slug:slug>/", views.categoria_tienda, name="categoria-tienda"),
    # Categorías Centro de Negocios
    path("comercial/negocios/<slug:slug>/", views.categoria_negocios, name="categoria-negocios"),
    # Integrantes UT
    path("integrantes/", views.integrantes_soluciones, name="integrantes-soluciones"),
]

