from __future__ import annotations

from django.shortcuts import render


def home(request):
    return render(request, "emil/ut_administracion/home.html")


def control_cuentas(request):
    return render(request, "emil/ut_administracion/control_cuentas.html")


def coordinacion_gestion_social(request):
    return render(request, "emil/ut_administracion/coordinacion_gestion_social.html")


def administracion_general(request):
    return render(request, "emil/ut_administracion/administracion_general.html")
