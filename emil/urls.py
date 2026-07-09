from __future__ import annotations

from django.urls import include, path

from . import views

app_name = "emil"

urlpatterns = [
    path("", views.portal_emil, name="portal"),
    path("e/<str:codigo_emil>/", views.portal_emil, name="portal-emil"),
    path("centro-comercial-virtual/", views.centro_comercial_virtual_emil, name="centro-comercial-virtual"),
    path("centro-negocios/", views.centro_negocios_emil, name="centro-negocios"),
    path("umac/", views.umac_emil, name="umac"),
    path("umac/comercial/", views.umac_comercial_emil, name="umac-comercial"),
    path("umac/tecnica/", views.umac_tecnica_emil, name="umac-tecnica"),
    path("umac/comunal/", views.umac_comunal_emil, name="umac-comunal"),
    path("estructura/", views.estructura_emil, name="estructura"),
    path("administracion/", include(("emil.ut_administracion.urls", "emil_ut_administracion"))),
    path("produccion/", include(("emil.ut_produccion.urls", "emil_ut_produccion"))),
    path("soluciones/", include(("emil.ut_soluciones.urls", "emil_ut_soluciones"))),
]
