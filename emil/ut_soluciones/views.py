from __future__ import annotations

from django.shortcuts import render
from django.core.paginator import Paginator


# Importar categorías y modelos
def _get_categoria_info(slug):
    """Obtiene información de la categoría por slug"""
    from emil.views import CCV_CATEGORIAS
    for cat in CCV_CATEGORIAS:
        if cat['slug'] == slug:
            return cat
    return None


def home(request):
    return render(request, "umss/home.html")


def umss(request):
    return render(request, "umss/umss.html")


def coordinacion_soluciones(request):
    return render(request, "coordinacion/coordinacion_soluciones.html")


def centro_soluciones(request):
    return render(request, "centro_soluciones.html")


def plan_neurona(request):
    from emil.models import PlanNeuronaProducto, PlanNeuronaAsesor, PlanNeuronaProductor
    
    # Estadísticas
    total_productos = PlanNeuronaProducto.objects.filter(activo=True).count()
    total_asesores = PlanNeuronaAsesor.objects.filter(activo=True).count()
    total_productores = PlanNeuronaProductor.objects.filter(activo=True).count()
    
    return render(request, "comercial/plan_neurona.html", {
        "total_productos": total_productos,
        "total_asesores": total_asesores,
        "total_productores": total_productores,
    })


def plan_neurona_asesores(request):
    from emil.models import PlanNeuronaAsesor
    
    asesores = PlanNeuronaAsesor.objects.filter(activo=True)
    
    return render(request, "comercial/plan_neurona_asesores.html", {
        "asesores": asesores,
    })


def plan_neurona_productores(request):
    from emil.models import PlanNeuronaProductor
    
    productores = PlanNeuronaProductor.objects.filter(activo=True)
    
    return render(request, "comercial/plan_neurona_productores.html", {
        "productores": productores,
    })


def plan_neurona_productos(request):
    from emil.models import PlanNeuronaProducto
    
    pagina = request.GET.get('page', 1)
    
    # Obtener productos de la página específica
    productos = PlanNeuronaProducto.objects.filter(activo=True, pagina=pagina).order_by('fila', 'columna')
    
    # Crear matriz 4x4
    grid = {}
    for fila in ['A', 'B', 'C', 'D']:
        grid[fila] = {}
        for col in ['1', '2', '3', '4']:
            grid[fila][col] = None
    
    # Llenar la matriz con productos
    for producto in productos:
        grid[producto.fila][producto.columna] = producto
    
    return render(request, "comercial/plan_neurona_productos.html", {
        "grid": grid,
        "pagina_actual": int(pagina),
    })


def categoria_tienda(request, slug):
    """Vista para mostrar anuncios de una categoría en la Tienda Virtual"""
    from emil.models import AnuncioTiendaVirtual
    
    categoria = _get_categoria_info(slug)
    if not categoria:
        categoria = {"nombre": slug.replace("_", " ").title(), "icono": None}
    
    # Filtrar anuncios activos de la categoría
    anuncios_list = AnuncioTiendaVirtual.objects.filter(
        categoria=slug,
        activo=True
    ).order_by('-destacado', '-fecha_creacion')
    
    # Paginación
    paginator = Paginator(anuncios_list, 12)  # 12 anuncios por página
    page_number = request.GET.get('page', 1)
    anuncios = paginator.get_page(page_number)
    
    return render(request, "comercial/categoria_tienda.html", {
        "categoria_nombre": categoria.get('nombre', slug),
        "categoria_icono": categoria.get('icono'),
        "categoria_slug": slug,
        "anuncios": anuncios,
        "is_paginated": paginator.num_pages > 1,
        "page_obj": anuncios,
    })


def categoria_negocios(request, slug):
    """Vista para mostrar oportunidades de una categoría en el Centro de Negocios"""
    from emil.models import OportunidadNegocio
    
    categoria = _get_categoria_info(slug)
    if not categoria:
        categoria = {"nombre": slug.replace("_", " ").title(), "icono": None}
    
    # Filtrar oportunidades activas de la categoría
    oportunidades_list = OportunidadNegocio.objects.filter(
        categoria=slug,
        activo=True
    ).order_by('-destacado', '-fecha_creacion')
    
    # Paginación
    paginator = Paginator(oportunidades_list, 10)  # 10 oportunidades por página
    page_number = request.GET.get('page', 1)
    oportunidades = paginator.get_page(page_number)
    
    return render(request, "comercial/categoria_negocios.html", {
        "categoria_nombre": categoria.get('nombre', slug),
        "categoria_icono": categoria.get('icono'),
        "categoria_slug": slug,
        "oportunidades": oportunidades,
        "is_paginated": paginator.num_pages > 1,
        "page_obj": oportunidades,
    })


def integrantes_soluciones(request):
    """Vista para mostrar integrantes de la UT Soluciones"""
    from emil.models import UnidadTrabajo, IntegranteUT, GrupoUT
    
    # Obtener UT Soluciones
    try:
        ut = UnidadTrabajo.objects.get(nombre='soluciones')
    except UnidadTrabajo.DoesNotExist:
        return render(request, "ut_soluciones/integrantes.html", {
            "error": "Unidad de Trabajo no encontrada"
        })
    
    # Filtrar integrantes activos
    grupo_filter = request.GET.get('grupo')
    integrantes_query = IntegranteUT.objects.filter(
        unidad_trabajo=ut,
        estado='activo'
    ).select_related('grupo').order_by('grupo__orden', 'nombre_completo')
    
    if grupo_filter:
        integrantes_query = integrantes_query.filter(grupo__id=grupo_filter)
    
    # Obtener grupos activos
    grupos = GrupoUT.objects.filter(
        unidad_trabajo=ut,
        activo=True
    ).order_by('orden')
    
    # Estadísticas
    total_integrantes = IntegranteUT.objects.filter(
        unidad_trabajo=ut,
        estado='activo'
    ).count()
    
    # Paginación
    paginator = Paginator(integrantes_query, 20)
    page_number = request.GET.get('page', 1)
    integrantes = paginator.get_page(page_number)
    
    return render(request, "ut_soluciones/integrantes.html", {
        "ut": ut,
        "integrantes": integrantes,
        "grupos": grupos,
        "grupo_seleccionado": grupo_filter,
        "total_integrantes": total_integrantes,
        "is_paginated": paginator.num_pages > 1,
        "page_obj": integrantes,
    })

