from __future__ import annotations

import re

from django.conf import settings
from django.db import connections
from django.http import Http404
from django.utils.text import slugify
from django.shortcuts import render


def _limpiar_codigo_emprodem(codigo: str) -> str:
    return re.sub(r"\D", "", codigo or "")


def _obtener_emil_contexto(codigo_emil: str | None) -> tuple[str | None, str | None, str | None]:
    if not codigo_emil:
        return None, None, None

    with connections["emprodem"].cursor() as cursor:
        cursor.execute(
            """
            SELECT codigo_emil, nombre_emil, codigo_emprodem, nombre_emprodem
            FROM comunidades_emil
            WHERE codigo_emil = %s
            LIMIT 1
            """,
            [codigo_emil],
        )
        row = cursor.fetchone()

    if not row:
        raise Http404("EMIL no encontrada")

    _, emil_nombre, codigo_emprodem, emprodem_nombre = row
    return emil_nombre, emprodem_nombre, codigo_emprodem


def _emprodem_public_base() -> str:
    return (getattr(settings, "EMPRODEM_PUBLIC_BASE_URL", "") or "").rstrip("/")


CCV_CATEGORIAS = [
    {"slug": "alimentos", "nombre": "Alimentos", "icono": "images/iconos/umac/alimentosicono.webp"},
    {"slug": "agroindustria", "nombre": "Agroindustria", "icono": "images/iconos/umac/agroindustriaicono.webp"},
    {"slug": "artes", "nombre": "Artes y Manualidades", "icono": "images/iconos/umac/artesicono.webp"},
    {"slug": "automotores", "nombre": "Automotores", "icono": "images/iconos/umac/automotoresicono.webp"},
    {"slug": "belleza", "nombre": "Belleza y Cuidado Personal", "icono": "images/iconos/umac/bellezaicono.webp"},
    {"slug": "calzado", "nombre": "Calzado", "icono": "images/iconos/umac/calzadoicono.webp"},
    {"slug": "carpinteria", "nombre": "Carpintería", "icono": "images/iconos/umac/carpinteriaicono.webp"},
    {"slug": "compusistemas", "nombre": "Computación y Sistemas", "icono": "images/iconos/umac/compusistemas_icono.webp"},
    {"slug": "confecciones", "nombre": "Confecciones", "icono": "images/iconos/umac/confeccionesicono.webp"},
    {"slug": "construccion", "nombre": "Construcción", "icono": "images/iconos/umac/construccionicono.webp"},
    {"slug": "deportes", "nombre": "Deportes", "icono": "images/iconos/umac/deportesicono.webp"},
    {"slug": "diversion", "nombre": "Diversión y Entretenimiento", "icono": "images/iconos/umac/diversionicono.webp"},
    {"slug": "electricos", "nombre": "Eléctricos", "icono": "images/iconos/umac/electricosicono.webp"},
    {"slug": "electronica", "nombre": "Electrónica", "icono": "images/iconos/umac/electronicaicono.webp"},
    {"slug": "eventos", "nombre": "Eventos", "icono": "images/iconos/umac/eventosicono.webp"},
    {"slug": "hogar", "nombre": "Hogar", "icono": "images/iconos/umac/hogaricono.webp"},
    {"slug": "impresion_medios", "nombre": "Impresores y Medios", "icono": "images/iconos/umac/impresion_medios_icono.webp"},
    {"slug": "industriales", "nombre": "Industriales", "icono": "images/iconos/umac/industrialesicono.webp"},
    {"slug": "inmuebles", "nombre": "Inmuebles", "icono": "images/iconos/umac/inmueblesicono.webp"},
    {"slug": "limpieza", "nombre": "Limpieza", "icono": "images/iconos/umac/limpiezaicono.webp"},
    {"slug": "manualidades", "nombre": "Manualidades", "icono": "images/iconos/umac/manualidadesicono.webp"},
    {"slug": "mascotas", "nombre": "Mascotas", "icono": "images/iconos/umac/mascotasicono.webp"},
    {"slug": "metalmecanica", "nombre": "Metalmecánica", "icono": "images/iconos/umac/metalmecanicaicono.webp"},
    {"slug": "mineria", "nombre": "Minería", "icono": "images/iconos/umac/mineriaicono.webp"},
    {"slug": "musica", "nombre": "Música", "icono": "images/iconos/umac/musicaicono.webp"},
    {"slug": "quimicos", "nombre": "Químicos", "icono": "images/iconos/umac/quimicosicono.webp"},
    {"slug": "salud", "nombre": "Salud", "icono": "images/iconos/umac/saludicono.webp"},
    {"slug": "telecomunicaciones", "nombre": "Telecomunicaciones", "icono": "images/iconos/umac/telecomunicacionesicono.webp"},
    {"slug": "transporte_logistica", "nombre": "Transporte y Logística", "icono": "images/iconos/umac/transporte_logisticaicono.webp"},
    {"slug": "uso_personal", "nombre": "Uso Personal", "icono": "images/iconos/umac/uso_personalicono.webp"},
]


def portal_emil(request, codigo_emil: str | None = None):
    emil_nombre = None
    emprodem_nombre = None
    codigo_emprodem = None

    if codigo_emil:
        emil_nombre, emprodem_nombre, codigo_emprodem = _obtener_emil_contexto(codigo_emil)

    efams_total = 0
    if codigo_emprodem:
        codigo_tabla = _limpiar_codigo_emprodem(codigo_emprodem)
        if codigo_tabla:
            with connections["default"].cursor() as cursor:
                cursor.execute(f"SELECT COUNT(*) FROM emil_{codigo_tabla}_efams WHERE codigo_emil = %s", [codigo_emil])
                efams_total = cursor.fetchone()[0]

    emprodem_base = _emprodem_public_base()
    emil_registro_url = (
        f"{emprodem_base}/registro/emil/{codigo_emprodem}/"
        if emprodem_base and codigo_emprodem
        else ""
    )
    efam_registro_url = (
        f"{emprodem_base}/registro/efam/{codigo_emprodem}/"
        if emprodem_base and codigo_emprodem
        else ""
    )
    emprodem_slug = slugify(emprodem_nombre or "")
    emprodem_portal_url = (
        f"https://{emprodem_slug}.cocogum.com.co"
        if emprodem_slug
        else (
            f"{emprodem_base}/e/{codigo_emprodem}/"
            if emprodem_base and codigo_emprodem
            else ""
        )
    )
    cocogum_url = getattr(settings, "COCOGUM_PUBLIC_URL", "")

    return render(
        request,
        "emil/portal_emil.html",
        {
            "codigo_emil": codigo_emil,
            "emil_nombre": emil_nombre,
            "emprodem_nombre": emprodem_nombre,
            "efams_total": efams_total,
            "emil_registro_url": emil_registro_url,
            "efam_registro_url": efam_registro_url,
            "emprodem_portal_url": emprodem_portal_url,
            "cocogum_url": cocogum_url,
        },
    )


def plan_neurona_emil(request):
    codigo_emil = request.GET.get("codigo_emil")
    emil_nombre, emprodem_nombre, codigo_emprodem = _obtener_emil_contexto(codigo_emil)
    emprodem_base = _emprodem_public_base()
    emprodem_anuncios_url = (
        f"{emprodem_base}/e/{codigo_emprodem}/solicitar-anuncio/"
        if emprodem_base and codigo_emprodem
        else ""
    )
    return render(
        request,
        "emil/plan_neurona.html",
        {
            "codigo_emil": codigo_emil,
            "emil_nombre": emil_nombre,
            "emprodem_nombre": emprodem_nombre,
            "emprodem_anuncios_url": emprodem_anuncios_url,
        },
    )


def centro_comercial_virtual_emil(request):
    codigo_emil = request.GET.get("codigo_emil")
    emil_nombre, emprodem_nombre, codigo_emprodem = _obtener_emil_contexto(codigo_emil)
    emprodem_base = _emprodem_public_base()
    emprodem_anuncios_url = (
        f"{emprodem_base}/e/{codigo_emprodem}/solicitar-anuncio/"
        if emprodem_base and codigo_emprodem
        else ""
    )
    categorias = [
        {
            **cat,
            "url": (
                f"{emprodem_base}/e/{codigo_emprodem}/soluciones/red-comercial/tienda-virtual/{cat['slug']}/"
                if emprodem_base and codigo_emprodem
                else ""
            ),
        }
        for cat in CCV_CATEGORIAS
    ]
    return render(
        request,
        "comercial/tienda_virtual.html",
        {
            "codigo_emil": codigo_emil,
            "emil_nombre": emil_nombre,
            "emprodem_nombre": emprodem_nombre,
            "emprodem_anuncios_url": emprodem_anuncios_url,
            "ccv_categorias": categorias,
        },
    )


def centro_negocios_emil(request):
    codigo_emil = request.GET.get("codigo_emil")
    emil_nombre, emprodem_nombre, codigo_emprodem = _obtener_emil_contexto(codigo_emil)
    emprodem_base = _emprodem_public_base()
    categorias = [
        {
            **cat,
            "url": (
                f"{emprodem_base}/e/{codigo_emprodem}/soluciones/red-comercial/centro-negocios/{cat['slug']}/"
                if emprodem_base and codigo_emprodem
                else ""
            ),
        }
        for cat in CCV_CATEGORIAS
    ]
    return render(
        request,
        "comercial/centro_negocios.html",
        {
            "codigo_emil": codigo_emil,
            "emil_nombre": emil_nombre,
            "emprodem_nombre": emprodem_nombre,
            "centro_negocios_categorias": categorias,
        },
    )


def umac_emil(request):
    codigo_emil = request.GET.get("codigo_emil")
    emil_nombre, emprodem_nombre, codigo_emprodem = _obtener_emil_contexto(codigo_emil)
    emprodem_base = _emprodem_public_base()
    emprodem_anuncios_url = (
        f"{emprodem_base}/e/{codigo_emprodem}/solicitar-anuncio/"
        if emprodem_base and codigo_emprodem
        else ""
    )
    emprodem_umac_url = (
        f"{emprodem_base}/e/{codigo_emprodem}/umac/"
        if emprodem_base and codigo_emprodem
        else ""
    )
    return render(
        request,
        "emil/umac.html",
        {
            "codigo_emil": codigo_emil,
            "emil_nombre": emil_nombre,
            "emprodem_nombre": emprodem_nombre,
            "emprodem_anuncios_url": emprodem_anuncios_url,
            "emprodem_umac_url": emprodem_umac_url,
        },
    )


def umac_comercial_emil(request):
    codigo_emil = request.GET.get("codigo_emil")
    emil_nombre, emprodem_nombre, codigo_emprodem = _obtener_emil_contexto(codigo_emil)
    emprodem_base = _emprodem_public_base()
    emprodem_umac_url = (
        f"{emprodem_base}/e/{codigo_emprodem}/umac/"
        if emprodem_base and codigo_emprodem
        else ""
    )
    return render(
        request,
        "emil/umac_comercial.html",
        {
            "codigo_emil": codigo_emil,
            "emil_nombre": emil_nombre,
            "emprodem_nombre": emprodem_nombre,
            "emprodem_umac_url": emprodem_umac_url,
        },
    )


def umac_tecnica_emil(request):
    codigo_emil = request.GET.get("codigo_emil")
    emil_nombre, emprodem_nombre, codigo_emprodem = _obtener_emil_contexto(codigo_emil)
    emprodem_base = _emprodem_public_base()
    emprodem_umac_url = (
        f"{emprodem_base}/e/{codigo_emprodem}/umac/"
        if emprodem_base and codigo_emprodem
        else ""
    )
    return render(
        request,
        "emil/umac_tecnica.html",
        {
            "codigo_emil": codigo_emil,
            "emil_nombre": emil_nombre,
            "emprodem_nombre": emprodem_nombre,
            "emprodem_umac_url": emprodem_umac_url,
        },
    )


def umac_comunal_emil(request):
    codigo_emil = request.GET.get("codigo_emil")
    emil_nombre, emprodem_nombre, codigo_emprodem = _obtener_emil_contexto(codigo_emil)
    emprodem_base = _emprodem_public_base()
    emprodem_umac_url = (
        f"{emprodem_base}/e/{codigo_emprodem}/umac/"
        if emprodem_base and codigo_emprodem
        else ""
    )
    return render(
        request,
        "emil/umac_comunal.html",
        {
            "codigo_emil": codigo_emil,
            "emil_nombre": emil_nombre,
            "emprodem_nombre": emprodem_nombre,
            "emprodem_umac_url": emprodem_umac_url,
        },
    )


def estructura_emil(request):
    return render(request, "emil/estructura_emil.html")
