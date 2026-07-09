from __future__ import annotations

from django.contrib import admin
from django.utils.html import format_html

from .models import (
    AnuncioTiendaVirtual,
    OportunidadNegocio,
    PlanNeuronaProducto,
    PlanNeuronaAsesor,
    PlanNeuronaProductor,
    # Estructura UTs
    UnidadTrabajo,
    GrupoUT,
    IntegranteUT,
    # Sistema de contratos
    Contrato,
    AsignacionContrato,
    Cumplido,
)


@admin.register(AnuncioTiendaVirtual)
class AnuncioTiendaVirtualAdmin(admin.ModelAdmin):
    list_display = ['titulo', 'categoria', 'precio', 'anunciante', 'activo', 'destacado', 'fecha_creacion']
    list_filter = ['categoria', 'activo', 'destacado', 'fecha_creacion']
    search_fields = ['titulo', 'descripcion', 'anunciante']
    list_editable = ['activo', 'destacado']
    readonly_fields = ['fecha_creacion', 'fecha_modificacion']
    
    fieldsets = (
        ('Información del Anuncio', {
            'fields': ('titulo', 'descripcion', 'categoria', 'precio', 'imagen')
        }),
        ('Datos del Anunciante', {
            'fields': ('anunciante', 'contacto_telefono', 'contacto_email')
        }),
        ('Configuración', {
            'fields': ('activo', 'destacado')
        }),
        ('Metadatos', {
            'fields': ('fecha_creacion', 'fecha_modificacion'),
            'classes': ('collapse',)
        }),
    )
    
    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return qs.select_related()


@admin.register(OportunidadNegocio)
class OportunidadNegocioAdmin(admin.ModelAdmin):
    list_display = ['titulo', 'tipo', 'categoria', 'empresa', 'monto_inversion', 'activo', 'destacado', 'fecha_creacion']
    list_filter = ['tipo', 'categoria', 'activo', 'destacado', 'fecha_creacion']
    search_fields = ['titulo', 'descripcion', 'empresa', 'contacto_nombre']
    list_editable = ['activo', 'destacado']
    readonly_fields = ['fecha_creacion', 'fecha_modificacion']
    
    fieldsets = (
        ('Información de la Oportunidad', {
            'fields': ('titulo', 'descripcion', 'tipo', 'categoria', 'monto_inversion', 'ubicacion')
        }),
        ('Datos de Contacto', {
            'fields': ('empresa', 'contacto_nombre', 'contacto_telefono', 'contacto_email')
        }),
        ('Configuración', {
            'fields': ('activo', 'destacado', 'fecha_vencimiento')
        }),
        ('Metadatos', {
            'fields': ('fecha_creacion', 'fecha_modificacion'),
            'classes': ('collapse',)
        }),
    )


@admin.register(PlanNeuronaProducto)
class PlanNeuronaProductoAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'precio', 'get_posicion', 'pagina', 'productor_nombre', 'activo', 'destacado']
    list_filter = ['fila', 'columna', 'pagina', 'activo', 'destacado']
    search_fields = ['nombre', 'descripcion', 'productor_nombre', 'asesor_nombre']
    list_editable = ['activo', 'destacado']
    readonly_fields = ['fecha_creacion', 'fecha_modificacion', 'posicion_visual']
    
    fieldsets = (
        ('Información del Producto', {
            'fields': ('nombre', 'descripcion', 'precio', 'imagen')
        }),
        ('Posicionamiento en Grid', {
            'fields': ('fila', 'columna', 'pagina', 'posicion_visual'),
            'description': 'Posición del producto en el grid 4x4. Cada combinación de fila+columna+página debe ser única.'
        }),
        ('Vinculación', {
            'fields': ('productor_nombre', 'asesor_nombre')
        }),
        ('Configuración', {
            'fields': ('activo', 'destacado')
        }),
        ('Metadatos', {
            'fields': ('fecha_creacion', 'fecha_modificacion'),
            'classes': ('collapse',)
        }),
    )
    
    def get_posicion(self, obj):
        return format_html(
            '<span style="background: #6b3fbf; color: white; padding: 3px 8px; border-radius: 4px; font-weight: bold;">{}</span>',
            obj.get_posicion_display()
        )
    get_posicion.short_description = 'Posición'
    
    def posicion_visual(self, obj):
        if obj.pk:
            return format_html(
                '<div style="background: linear-gradient(135deg, #f3e9ff 0%, #e8d5ff 100%); padding: 15px; border-radius: 8px; text-align: center;">'
                '<strong style="font-size: 24px; color: #6b3fbf;">{}</strong><br>'
                '<span style="color: #666;">Página {}</span>'
                '</div>',
                obj.get_posicion_display(),
                obj.pagina
            )
        return "Guardá para ver la posición"
    posicion_visual.short_description = 'Visualización de Posición'


@admin.register(PlanNeuronaAsesor)
class PlanNeuronaAsesorAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'especialidad', 'telefono', 'email', 'activo', 'orden']
    list_filter = ['activo', 'especialidad']
    search_fields = ['nombre', 'especialidad', 'biografia']
    list_editable = ['activo', 'orden']
    readonly_fields = ['fecha_creacion']
    
    fieldsets = (
        ('Información Personal', {
            'fields': ('nombre', 'especialidad', 'foto', 'biografia')
        }),
        ('Contacto', {
            'fields': ('telefono', 'email')
        }),
        ('Configuración', {
            'fields': ('activo', 'orden')
        }),
        ('Metadatos', {
            'fields': ('fecha_creacion',),
            'classes': ('collapse',)
        }),
    )


@admin.register(PlanNeuronaProductor)
class PlanNeuronaProductorAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'tipo_produccion', 'ubicacion', 'telefono', 'activo', 'orden']
    list_filter = ['activo', 'ubicacion']
    search_fields = ['nombre', 'tipo_produccion', 'descripcion']
    list_editable = ['activo', 'orden']
    readonly_fields = ['fecha_creacion']
    
    fieldsets = (
        ('Información del Productor', {
            'fields': ('nombre', 'tipo_produccion', 'ubicacion', 'foto', 'descripcion')
        }),
        ('Contacto', {
            'fields': ('telefono', 'email')
        }),
        ('Configuración', {
            'fields': ('activo', 'orden')
        }),
        ('Metadatos', {
            'fields': ('fecha_creacion',),
            'classes': ('collapse',)
        }),
    )


# Personalización del sitio admin
admin.site.site_header = "EMIL - Administración"
admin.site.site_title = "EMIL Admin"
admin.site.index_title = "Panel de Administración EMIL"


# =============================================================================
# ADMIN PARA UNIDADES DE TRABAJO E INTEGRANTES
# =============================================================================

@admin.register(UnidadTrabajo)
class UnidadTrabajoAdmin(admin.ModelAdmin):
    list_display = ['get_nombre_display', 'codigo', 'responsable', 'get_total_integrantes', 'get_total_grupos', 'activa']
    list_filter = ['nombre', 'activa']
    search_fields = ['codigo', 'descripcion', 'responsable']
    readonly_fields = ['fecha_creacion', 'fecha_modificacion']
    
    fieldsets = (
        ('Información General', {
            'fields': ('codigo', 'nombre', 'descripcion', 'responsable')
        }),
        ('Estado', {
            'fields': ('activa',)
        }),
        ('Metadatos', {
            'fields': ('fecha_creacion', 'fecha_modificacion'),
            'classes': ('collapse',)
        }),
    )
    
    def get_total_integrantes(self, obj):
        count = obj.integrantes.filter(estado='activo').count()
        return format_html(
            '<span style="background: #4caf50; color: white; padding: 3px 10px; border-radius: 12px; font-weight: bold;">{}</span>',
            count
        )
    get_total_integrantes.short_description = 'Integrantes Activos'
    
    def get_total_grupos(self, obj):
        count = obj.grupos.filter(activo=True).count()
        return format_html(
            '<span style="background: #2196f3; color: white; padding: 3px 10px; border-radius: 12px;">{}</span>',
            count
        )
    get_total_grupos.short_description = 'Grupos Activos'


class IntegranteUTInline(admin.TabularInline):
    model = IntegranteUT
    extra = 0
    fields = ['nombre_completo', 'codigo_familiar', 'estado', 'creditos_vavir']
    readonly_fields = ['creditos_vavir']


@admin.register(GrupoUT)
class GrupoUTAdmin(admin.ModelAdmin):
    list_display = ['nombre', 'unidad_trabajo', 'codigo', 'get_total_integrantes', 'activo', 'orden']
    list_filter = ['unidad_trabajo', 'activo']
    search_fields = ['nombre', 'codigo', 'descripcion']
    list_editable = ['activo', 'orden']
    readonly_fields = ['fecha_creacion']
    inlines = [IntegranteUTInline]
    
    fieldsets = (
        ('Información del Grupo', {
            'fields': ('unidad_trabajo', 'nombre', 'codigo', 'descripcion')
        }),
        ('Configuración', {
            'fields': ('activo', 'orden')
        }),
        ('Metadatos', {
            'fields': ('fecha_creacion',),
            'classes': ('collapse',)
        }),
    )
    
    def get_total_integrantes(self, obj):
        count = obj.integrantes.filter(estado='activo').count()
        return format_html(
            '<span style="background: #ff9800; color: white; padding: 2px 8px; border-radius: 10px;">{}</span>',
            count
        )
    get_total_integrantes.short_description = 'Integrantes'


@admin.register(IntegranteUT)
class IntegranteUTAdmin(admin.ModelAdmin):
    list_display = [
        'nombre_completo', 'codigo_familiar', 'unidad_trabajo', 'grupo', 
        'estado', 'get_creditos_vavir', 'fecha_ingreso'
    ]
    list_filter = ['unidad_trabajo', 'grupo', 'estado', 'fecha_ingreso']
    search_fields = ['nombre_completo', 'codigo_familiar', 'documento', 'email']
    list_editable = ['estado']
    readonly_fields = ['fecha_creacion', 'fecha_modificacion', 'get_total_asignaciones', 'get_cumplidos_aprobados']
    date_hierarchy = 'fecha_ingreso'
    
    fieldsets = (
        ('Datos Personales', {
            'fields': ('codigo_familiar', 'nombre_completo', 'documento', 'telefono', 'email')
        }),
        ('Asignación a UT', {
            'fields': ('unidad_trabajo', 'grupo', 'competencias')
        }),
        ('Estado y Créditos', {
            'fields': ('estado', 'creditos_vavir', 'fecha_ingreso'),
            'description': 'Los créditos VAVIR se acumulan automáticamente al aprobar cumplidos.'
        }),
        ('Estadísticas', {
            'fields': ('get_total_asignaciones', 'get_cumplidos_aprobados'),
            'classes': ('collapse',)
        }),
        ('Metadatos', {
            'fields': ('fecha_creacion', 'fecha_modificacion'),
            'classes': ('collapse',)
        }),
    )
    
    def get_creditos_vavir(self, obj):
        return format_html(
            '<span style="background: #ffd700; color: #333; padding: 4px 12px; border-radius: 12px; font-weight: bold;">₡ {}</span>',
            f"{obj.creditos_vavir:,.2f}"
        )
    get_creditos_vavir.short_description = 'Créditos VAVIR'
    
    def get_total_asignaciones(self, obj):
        if obj.pk:
            total = obj.asignaciones.count()
            activas = obj.asignaciones.filter(estado__in=['asignado', 'aceptado', 'en_proceso']).count()
            return format_html(
                'Total: <strong>{}</strong> | Activas: <strong style="color: #4caf50;">{}</strong>',
                total, activas
            )
        return "Sin asignaciones"
    get_total_asignaciones.short_description = 'Asignaciones'
    
    def get_cumplidos_aprobados(self, obj):
        if obj.pk:
            aprobados = Cumplido.objects.filter(
                asignacion__integrante=obj,
                estado='aprobado'
            ).count()
            return format_html(
                '<span style="color: #4caf50; font-weight: bold;">✓ {}</span>',
                aprobados
            )
        return "0"
    get_cumplidos_aprobados.short_description = 'Cumplidos Aprobados'


# =============================================================================
# ADMIN PARA SISTEMA DE CONTRATOS
# =============================================================================

@admin.register(Contrato)
class ContratoAdmin(admin.ModelAdmin):
    list_display = [
        'codigo', 'titulo', 'tipo', 'unidad_trabajo', 'estado', 
        'get_valor_total', 'get_creditos_vavir', 'fecha_inicio', 'fecha_fin'
    ]
    list_filter = ['tipo', 'estado', 'unidad_trabajo', 'fecha_inicio']
    search_fields = ['codigo', 'titulo', 'descripcion', 'cliente']
    readonly_fields = ['fecha_creacion', 'fecha_modificacion', 'fecha_recepcion', 'get_asignaciones_count']
    date_hierarchy = 'fecha_inicio'
    
    fieldsets = (
        ('Información del Contrato', {
            'fields': ('codigo', 'titulo', 'descripcion', 'tipo', 'cliente')
        }),
        ('Asignación', {
            'fields': ('unidad_trabajo', 'estado')
        }),
        ('Valores', {
            'fields': ('valor_total', 'creditos_vavir_total'),
            'description': 'Los créditos VAVIR se distribuyen entre los integrantes asignados.'
        }),
        ('Fechas', {
            'fields': ('fecha_inicio', 'fecha_fin', 'fecha_recepcion')
        }),
        ('Estadísticas', {
            'fields': ('get_asignaciones_count',),
            'classes': ('collapse',)
        }),
        ('Observaciones', {
            'fields': ('observaciones',),
            'classes': ('collapse',)
        }),
        ('Metadatos', {
            'fields': ('fecha_creacion', 'fecha_modificacion'),
            'classes': ('collapse',)
        }),
    )
    
    def get_valor_total(self, obj):
        return format_html(
            '<span style="color: #4caf50; font-weight: bold;">$ {:,.0f}</span>',
            obj.valor_total
        )
    get_valor_total.short_description = 'Valor (COP)'
    
    def get_creditos_vavir(self, obj):
        return format_html(
            '<span style="background: #ffd700; color: #333; padding: 3px 10px; border-radius: 10px; font-weight: bold;">₡ {:,.2f}</span>',
            obj.creditos_vavir_total
        )
    get_creditos_vavir.short_description = 'Créditos VAVIR'
    
    def get_asignaciones_count(self, obj):
        if obj.pk:
            total = obj.asignaciones.count()
            completadas = obj.asignaciones.filter(estado='completado').count()
            return format_html(
                'Total: <strong>{}</strong> | Completadas: <strong style="color: #4caf50;">{}</strong>',
                total, completadas
            )
        return "Sin asignaciones"
    get_asignaciones_count.short_description = 'Asignaciones'


@admin.register(AsignacionContrato)
class AsignacionContratoAdmin(admin.ModelAdmin):
    list_display = [
        'get_contrato_codigo', 'integrante', 'grupo', 'estado',
        'get_porcentaje', 'get_creditos', 'fecha_asignacion'
    ]
    list_filter = ['estado', 'grupo__unidad_trabajo', 'grupo', 'fecha_asignacion']
    search_fields = [
        'contrato__codigo', 'contrato__titulo', 
        'integrante__nombre_completo', 'integrante__codigo_familiar'
    ]
    readonly_fields = [
        'fecha_asignacion', 'fecha_aceptacion', 'fecha_inicio', 
        'fecha_entrega', 'get_tiene_cumplido'
    ]
    date_hierarchy = 'fecha_asignacion'
    
    fieldsets = (
        ('Asignación', {
            'fields': ('contrato', 'integrante', 'grupo')
        }),
        ('Participación', {
            'fields': ('porcentaje_participacion', 'creditos_vavir_asignados'),
            'description': 'El porcentaje determina la proporción del contrato asignada.'
        }),
        ('Estado y Fechas', {
            'fields': (
                'estado', 'fecha_asignacion', 'fecha_aceptacion', 
                'fecha_inicio', 'fecha_entrega'
            )
        }),
        ('Cumplido', {
            'fields': ('get_tiene_cumplido',),
            'classes': ('collapse',)
        }),
        ('Notas', {
            'fields': ('notas_asignacion', 'notas_integrante'),
            'classes': ('collapse',)
        }),
    )
    
    def get_contrato_codigo(self, obj):
        return format_html(
            '<a href="/admin/emil/contrato/{}/change/" style="font-weight: bold;">{}</a>',
            obj.contrato.pk, obj.contrato.codigo
        )
    get_contrato_codigo.short_description = 'Contrato'
    
    def get_porcentaje(self, obj):
        return format_html(
            '<span style="background: #2196f3; color: white; padding: 3px 8px; border-radius: 8px;">{}%</span>',
            obj.porcentaje_participacion
        )
    get_porcentaje.short_description = '% Particip.'
    
    def get_creditos(self, obj):
        return format_html(
            '<span style="color: #ff9800; font-weight: bold;">₡ {:,.2f}</span>',
            obj.creditos_vavir_asignados
        )
    get_creditos.short_description = 'Créditos'
    
    def get_tiene_cumplido(self, obj):
        if obj.pk:
            try:
                cumplido = obj.cumplido
                estado_color = {
                    'pendiente': '#ff9800',
                    'revision': '#2196f3',
                    'aprobado': '#4caf50',
                    'rechazado': '#f44336',
                }.get(cumplido.estado, '#666')
                return format_html(
                    '<a href="/admin/emil/cumplido/{}/change/" style="color: {}; font-weight: bold;">✓ {}</a>',
                    cumplido.pk, estado_color, cumplido.get_estado_display()
                )
            except Cumplido.DoesNotExist:
                return format_html('<span style="color: #999;">Sin cumplido</span>')
        return "—"
    get_tiene_cumplido.short_description = 'Cumplido'


@admin.register(Cumplido)
class CumplidoAdmin(admin.ModelAdmin):
    list_display = [
        'get_contrato', 'get_integrante', 'estado', 
        'get_creditos_aprobados', 'fecha_entrega', 'fecha_revision'
    ]
    list_filter = ['estado', 'fecha_entrega', 'fecha_revision']
    search_fields = [
        'asignacion__contrato__codigo', 
        'asignacion__integrante__nombre_completo',
        'descripcion_trabajo', 'revisor'
    ]
    readonly_fields = ['fecha_entrega', 'fecha_revision', 'fecha_acreditacion']
    date_hierarchy = 'fecha_entrega'
    
    fieldsets = (
        ('Asignación Relacionada', {
            'fields': ('asignacion',)
        }),
        ('Entrega del Cumplido', {
            'fields': ('descripcion_trabajo', 'evidencias', 'fecha_entrega')
        }),
        ('Revisión', {
            'fields': ('estado', 'revisor', 'fecha_revision', 'observaciones_revisor'),
            'description': 'Al aprobar, se acreditan automáticamente los créditos VAVIR al integrante.'
        }),
        ('Créditos VAVIR', {
            'fields': ('creditos_aprobados', 'fecha_acreditacion')
        }),
    )
    
    def get_contrato(self, obj):
        return format_html(
            '<a href="/admin/emil/contrato/{}/change/"><strong>{}</strong></a>',
            obj.asignacion.contrato.pk, obj.asignacion.contrato.codigo
        )
    get_contrato.short_description = 'Contrato'
    
    def get_integrante(self, obj):
        return obj.asignacion.integrante.nombre_completo
    get_integrante.short_description = 'Integrante'
    
    def get_creditos_aprobados(self, obj):
        if obj.creditos_aprobados:
            return format_html(
                '<span style="background: #4caf50; color: white; padding: 4px 12px; border-radius: 12px; font-weight: bold;">₡ {:,.2f}</span>',
                obj.creditos_aprobados
            )
        return format_html('<span style="color: #999;">Pendiente</span>')
    get_creditos_aprobados.short_description = 'Créditos Aprobados'
    
    def save_model(self, request, obj, form, change):
        # Si se aprueba el cumplido, acreditar créditos VAVIR
        if obj.estado == 'aprobado' and not obj.fecha_acreditacion:
            from django.utils import timezone
            obj.fecha_acreditacion = timezone.now()
            obj.creditos_aprobados = obj.asignacion.creditos_vavir_asignados
            
            # Acreditar al integrante
            integrante = obj.asignacion.integrante
            integrante.creditos_vavir += obj.creditos_aprobados
            integrante.save()
            
            # Actualizar estado de asignación
            obj.asignacion.estado = 'completado'
            obj.asignacion.save()
        
        super().save_model(request, obj, form, change)

