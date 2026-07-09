from __future__ import annotations

from django.shortcuts import render


def home(request):
    return render(request, "emil/ut_produccion/home.html")


def coordinacion(request):
    return render(request, "emil/ut_produccion/coordinacion.html")


def recursos_humanos(request):
    return render(request, "emil/ut_produccion/recursos_humanos.html")


def proyectos_id(request):
    return render(request, "emil/ut_produccion/proyectos_id.html")
