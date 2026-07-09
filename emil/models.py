from __future__ import annotations

from django.db import models
from django.utils import timezone


class AnuncioTiendaVirtual(models.Model):
    """Anuncios de productos/servicios en la Tienda Virtual del CCV"""
    
    CATEGORIA_CHOICES = [
        ('alimentos', 'Alimentos'),
        ('agroindustria', 'Agroindustria'),
        ('artes', 'Artes y Manualidades'),
        ('automotores', 'Automotores'),
        ('belleza', 'Belleza y Cuidado Personal'),
        ('calzado', 'Calzado'),
        ('carpinteria', 'Carpintería'),
        ('compusistemas', 'Computación y Sistemas'),
        ('confecciones', 'Confecciones'),
        ('construccion', 'Construcción'),
        ('deportes', 'Deportes'),
        ('diversion', 'Diversión y Entretenimiento'),
        ('electricos', 'Eléctricos'),
        ('electronica', 'Electrónica'),
        ('eventos', 'Eventos'),
        ('hogar', 'Hogar'),
        ('impresion_medios', 'Impresores y Medios'),
        ('industriales', 'Industriales'),
        ('inmuebles', 'Inmuebles'),
        ('limpieza', 'Limpieza'),
        ('manualidades', 'Manualidades'),
        ('mascotas', 'Mascotas'),
        ('metalmecanica', 'Metalmecánica'),
        ('mineria', 'Minería'),
        ('musica', 'Música'),
        ('quimicos', 'Químicos'),
        ('salud', 'Salud'),
        ('telecomunicaciones', 'Telecomunicaciones'),
        ('transporte_logistica', 'Transporte y Logística'),
        ('uso_personal', 'Uso Personal'),
    ]
    
    titulo = models.CharField(max_length=200, help_text="Título del anuncio")
    descripcion = models.TextField(help_text="Descripción detallada del producto/servicio")
    categoria = models.CharField(max_length=50, choices=CATEGORIA_CHOICES, db_index=True)
    precio = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True, help_text="Precio en COP")
    anunciante = models.CharField(max_length=200, help_text="Nombre del anunciante (EFAM, EMIL, etc.)")
    contacto_telefono = models.CharField(max_length=50, blank=True)
    contacto_email = models.EmailField(blank=True)
    imagen = models.ImageField(upload_to='anuncios/tienda/', null=True, blank=True)
    
    activo = models.BooleanField(default=True, db_index=True)
    destacado = models.BooleanField(default=False, help_text="Mostrar en posición destacada")
    
    fecha_creacion = models.DateTimeField(default=timezone.now)
    fecha_modificacion = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Anuncio Tienda Virtual"
        verbose_name_plural = "Anuncios Tienda Virtual"
        ordering = ['-destacado', '-fecha_creacion']
        indexes = [
            models.Index(fields=['categoria', 'activo']),
            models.Index(fields=['-fecha_creacion']),
        ]
    
    def __str__(self):
        return f"{self.titulo} - {self.get_categoria_display()}"


class OportunidadNegocio(models.Model):
    """Oportunidades de negocio en el Centro de Negocios"""
    
    TIPO_CHOICES = [
        ('alianza', 'Alianza Comercial'),
        ('inversion', 'Oportunidad de Inversión'),
        ('proveedor', 'Búsqueda de Proveedor'),
        ('distribuidor', 'Búsqueda de Distribuidor'),
        ('socio', 'Búsqueda de Socio'),
        ('franquicia', 'Franquicia'),
        ('otro', 'Otro'),
    ]
    
    CATEGORIA_CHOICES = AnuncioTiendaVirtual.CATEGORIA_CHOICES
    
    titulo = models.CharField(max_length=200)
    descripcion = models.TextField()
    tipo = models.CharField(max_length=20, choices=TIPO_CHOICES, default='alianza')
    categoria = models.CharField(max_length=50, choices=CATEGORIA_CHOICES, db_index=True)
    
    empresa = models.CharField(max_length=200, help_text="Nombre de la empresa u organización")
    contacto_nombre = models.CharField(max_length=200)
    contacto_telefono = models.CharField(max_length=50)
    contacto_email = models.EmailField()
    
    monto_inversion = models.DecimalField(
        max_digits=15, decimal_places=2, null=True, blank=True,
        help_text="Monto estimado de inversión (COP)"
    )
    ubicacion = models.CharField(max_length=200, blank=True, help_text="Ciudad o región")
    
    activo = models.BooleanField(default=True, db_index=True)
    destacado = models.BooleanField(default=False)
    
    fecha_creacion = models.DateTimeField(default=timezone.now)
    fecha_modificacion = models.DateTimeField(auto_now=True)
    fecha_vencimiento = models.DateField(null=True, blank=True, help_text="Fecha límite de la oportunidad")
    
    class Meta:
        verbose_name = "Oportunidad de Negocio"
        verbose_name_plural = "Oportunidades de Negocio"
        ordering = ['-destacado', '-fecha_creacion']
        indexes = [
            models.Index(fields=['categoria', 'activo']),
            models.Index(fields=['tipo', 'activo']),
        ]
    
    def __str__(self):
        return f"{self.titulo} ({self.get_tipo_display()})"


class PlanNeuronaProducto(models.Model):
    """Productos en el Plan Neurona con posicionamiento en grid 4x4"""
    
    FILA_CHOICES = [('A', 'Fila A'), ('B', 'Fila B'), ('C', 'Fila C'), ('D', 'Fila D')]
    COLUMNA_CHOICES = [('1', 'Columna 1'), ('2', 'Columna 2'), ('3', 'Columna 3'), ('4', 'Columna 4')]
    
    nombre = models.CharField(max_length=200)
    descripcion = models.TextField()
    precio = models.DecimalField(max_digits=12, decimal_places=2, help_text="Precio en COP")
    imagen = models.ImageField(upload_to='plan_neurona/productos/', null=True, blank=True)
    
    # Posicionamiento en grid
    fila = models.CharField(max_length=1, choices=FILA_CHOICES, help_text="Fila en el grid (A-D)")
    columna = models.CharField(max_length=1, choices=COLUMNA_CHOICES, help_text="Columna en el grid (1-4)")
    pagina = models.PositiveIntegerField(default=1, help_text="Página del catálogo")
    
    productor_nombre = models.CharField(max_length=200, blank=True)
    asesor_nombre = models.CharField(max_length=200, blank=True)
    
    activo = models.BooleanField(default=True, db_index=True)
    destacado = models.BooleanField(default=False)
    
    fecha_creacion = models.DateTimeField(default=timezone.now)
    fecha_modificacion = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Producto Plan Neurona"
        verbose_name_plural = "Productos Plan Neurona"
        ordering = ['pagina', 'fila', 'columna']
        unique_together = [['fila', 'columna', 'pagina']]
        indexes = [
            models.Index(fields=['pagina', 'activo']),
            models.Index(fields=['fila', 'columna', 'pagina']),
        ]
        db_table = 'emil_planneuproducto'
    
    def __str__(self):
        return f"{self.nombre} ({self.get_posicion_display()})"
    
    def get_posicion_display(self):
        return f"{self.fila}{self.columna}"


class PlanNeuronaAsesor(models.Model):
    """Asesores del Plan Neurona"""
    
    nombre = models.CharField(max_length=200)
    especialidad = models.CharField(max_length=200, help_text="Área de especialización")
    telefono = models.CharField(max_length=50)
    email = models.EmailField()
    foto = models.ImageField(upload_to='plan_neurona/asesores/', null=True, blank=True)
    biografia = models.TextField(blank=True)
    
    activo = models.BooleanField(default=True, db_index=True)
    orden = models.PositiveIntegerField(default=0, help_text="Orden de visualización")
    
    fecha_creacion = models.DateTimeField(default=timezone.now)
    
    class Meta:
        verbose_name = "Asesor Plan Neurona"
        verbose_name_plural = "Asesores Plan Neurona"
        ordering = ['orden', 'nombre']
        db_table = 'emil_planneuasesor'
    
    def __str__(self):
        return f"{self.nombre} - {self.especialidad}"


class PlanNeuronaProductor(models.Model):
    """Productores del Plan Neurona"""
    
    nombre = models.CharField(max_length=200)
    tipo_produccion = models.CharField(max_length=200, help_text="Tipo de productos que produce")
    telefono = models.CharField(max_length=50)
    email = models.EmailField(blank=True)
    ubicacion = models.CharField(max_length=200, blank=True)
    foto = models.ImageField(upload_to='plan_neurona/productores/', null=True, blank=True)
    descripcion = models.TextField(blank=True)
    
    activo = models.BooleanField(default=True, db_index=True)
    orden = models.PositiveIntegerField(default=0)
    
    fecha_creacion = models.DateTimeField(default=timezone.now)
    
    class Meta:
        verbose_name = "Productor Plan Neurona"
        verbose_name_plural = "Productores Plan Neurona"
        ordering = ['orden', 'nombre']
        db_table = 'emil_planneuproductor'
    
    def __str__(self):
        return f"{self.nombre} - {self.tipo_produccion}"


# =============================================================================
# ESTRUCTURA DE UNIDADES DE TRABAJO (UTs) E INTEGRANTES
# =============================================================================

class UnidadTrabajo(models.Model):
    """
    Unidades de Trabajo de EMIL: Soluciones, Administración, Producción
    """
    UT_CHOICES = [
        ('soluciones', 'UT Soluciones'),
        ('administracion', 'UT Administración'),
        ('produccion', 'UT Producción'),
    ]
    
    codigo = models.CharField(max_length=50, unique=True, help_text="Código único de la UT")
    nombre = models.CharField(max_length=20, choices=UT_CHOICES, unique=True)
    descripcion = models.TextField(blank=True)
    responsable = models.CharField(max_length=200, blank=True)
    activa = models.BooleanField(default=True, db_index=True)
    
    fecha_creacion = models.DateTimeField(default=timezone.now)
    fecha_modificacion = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Unidad de Trabajo"
        verbose_name_plural = "Unidades de Trabajo"
        ordering = ['nombre']
    
    def __str__(self):
        return self.get_nombre_display()


class GrupoUT(models.Model):
    """
    Grupos dentro de cada Unidad de Trabajo para distribución de contratos
    """
    unidad_trabajo = models.ForeignKey(
        UnidadTrabajo, 
        on_delete=models.CASCADE, 
        related_name='grupos'
    )
    nombre = models.CharField(max_length=200, help_text="Nombre del grupo")
    codigo = models.CharField(max_length=50, unique=True)
    descripcion = models.TextField(blank=True)
    
    activo = models.BooleanField(default=True, db_index=True)
    orden = models.PositiveIntegerField(default=0)
    
    fecha_creacion = models.DateTimeField(default=timezone.now)
    
    class Meta:
        verbose_name = "Grupo UT"
        verbose_name_plural = "Grupos UT"
        ordering = ['unidad_trabajo', 'orden', 'nombre']
        unique_together = [['unidad_trabajo', 'nombre']]
    
    def __str__(self):
        return f"{self.unidad_trabajo.get_nombre_display()} - {self.nombre}"


class IntegranteUT(models.Model):
    """
    Integrantes de las Unidades de Trabajo
    Cada familia EFAM debe tener mínimo un integrante por UT
    """
    ESTADO_CHOICES = [
        ('activo', 'Activo'),
        ('inactivo', 'Inactivo'),
        ('suspendido', 'Suspendido'),
    ]
    
    # Datos personales
    codigo_familiar = models.CharField(max_length=50, help_text="Código de la familia EFAM")
    nombre_completo = models.CharField(max_length=200)
    documento = models.CharField(max_length=50, blank=True)
    telefono = models.CharField(max_length=50, blank=True)
    email = models.EmailField(blank=True)
    
    # Relación con UT y grupo
    unidad_trabajo = models.ForeignKey(
        UnidadTrabajo,
        on_delete=models.CASCADE,
        related_name='integrantes'
    )
    grupo = models.ForeignKey(
        GrupoUT,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='integrantes',
        help_text="Grupo asignado dentro de la UT"
    )
    
    # Estado y competencias
    estado = models.CharField(max_length=20, choices=ESTADO_CHOICES, default='activo', db_index=True)
    competencias = models.TextField(blank=True, help_text="Habilidades y competencias del integrante")
    
    # Créditos VAVIR acumulados
    creditos_vavir = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0,
        help_text="Créditos VAVIR acumulados"
    )
    
    # Metadatos
    fecha_ingreso = models.DateField(default=timezone.now)
    fecha_creacion = models.DateTimeField(default=timezone.now)
    fecha_modificacion = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Integrante UT"
        verbose_name_plural = "Integrantes UT"
        ordering = ['unidad_trabajo', 'nombre_completo']
        indexes = [
            models.Index(fields=['codigo_familiar', 'unidad_trabajo']),
            models.Index(fields=['estado']),
            models.Index(fields=['grupo']),
        ]
    
    def __str__(self):
        return f"{self.nombre_completo} - {self.unidad_trabajo.get_nombre_display()}"


# =============================================================================
# SISTEMA DE CONTRATOS Y ASIGNACIONES
# =============================================================================

class Contrato(models.Model):
    """
    Contratos recibidos por las Unidades de Trabajo
    """
    ESTADO_CHOICES = [
        ('pendiente', 'Pendiente de Asignación'),
        ('asignado', 'Asignado'),
        ('en_proceso', 'En Proceso'),
        ('completado', 'Completado'),
        ('cancelado', 'Cancelado'),
    ]
    
    TIPO_CHOICES = [
        ('comercial', 'Comercial'),
        ('produccion', 'Producción'),
        ('servicio', 'Servicio'),
        ('consultoria', 'Consultoría'),
        ('otro', 'Otro'),
    ]
    
    codigo = models.CharField(max_length=100, unique=True, help_text="Código único del contrato")
    titulo = models.CharField(max_length=200)
    descripcion = models.TextField()
    tipo = models.CharField(max_length=20, choices=TIPO_CHOICES, default='comercial')
    
    # Asignación a UT
    unidad_trabajo = models.ForeignKey(
        UnidadTrabajo,
        on_delete=models.CASCADE,
        related_name='contratos'
    )
    
    # Valores
    valor_total = models.DecimalField(max_digits=15, decimal_places=2, help_text="Valor total del contrato (COP)")
    creditos_vavir_total = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        help_text="Créditos VAVIR totales a distribuir"
    )
    
    # Fechas
    fecha_inicio = models.DateField()
    fecha_fin = models.DateField()
    fecha_recepcion = models.DateTimeField(default=timezone.now)
    
    # Estado
    estado = models.CharField(max_length=20, choices=ESTADO_CHOICES, default='pendiente', db_index=True)
    
    # Metadatos
    cliente = models.CharField(max_length=200, blank=True)
    observaciones = models.TextField(blank=True)
    fecha_creacion = models.DateTimeField(default=timezone.now)
    fecha_modificacion = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Contrato"
        verbose_name_plural = "Contratos"
        ordering = ['-fecha_recepcion']
        indexes = [
            models.Index(fields=['estado', '-fecha_recepcion']),
            models.Index(fields=['unidad_trabajo', 'estado']),
        ]
    
    def __str__(self):
        return f"{self.codigo} - {self.titulo}"


class AsignacionContrato(models.Model):
    """
    Asignación automática de contratos a integrantes de UTs
    El integrante queda "figurando" hasta entregar el cumplido
    """
    ESTADO_CHOICES = [
        ('asignado', 'Asignado'),
        ('aceptado', 'Aceptado'),
        ('en_proceso', 'En Proceso'),
        ('completado', 'Completado con Cumplido'),
        ('rechazado', 'Rechazado'),
    ]
    
    contrato = models.ForeignKey(
        Contrato,
        on_delete=models.CASCADE,
        related_name='asignaciones'
    )
    integrante = models.ForeignKey(
        IntegranteUT,
        on_delete=models.CASCADE,
        related_name='asignaciones'
    )
    grupo = models.ForeignKey(
        GrupoUT,
        on_delete=models.CASCADE,
        related_name='asignaciones'
    )
    
    # Detalles de asignación
    porcentaje_participacion = models.DecimalField(
        max_digits=5,
        decimal_places=2,
        default=100.00,
        help_text="Porcentaje de participación en el contrato"
    )
    creditos_vavir_asignados = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        help_text="Créditos VAVIR asignados por esta tarea"
    )
    
    # Estado
    estado = models.CharField(max_length=20, choices=ESTADO_CHOICES, default='asignado', db_index=True)
    
    # Fechas
    fecha_asignacion = models.DateTimeField(default=timezone.now)
    fecha_aceptacion = models.DateTimeField(null=True, blank=True)
    fecha_inicio = models.DateTimeField(null=True, blank=True)
    fecha_entrega = models.DateTimeField(null=True, blank=True)
    
    # Notas
    notas_asignacion = models.TextField(blank=True)
    notas_integrante = models.TextField(blank=True)
    
    class Meta:
        verbose_name = "Asignación de Contrato"
        verbose_name_plural = "Asignaciones de Contratos"
        ordering = ['-fecha_asignacion']
        indexes = [
            models.Index(fields=['integrante', 'estado']),
            models.Index(fields=['contrato', 'estado']),
            models.Index(fields=['estado', '-fecha_asignacion']),
        ]
    
    def __str__(self):
        return f"{self.contrato.codigo} → {self.integrante.nombre_completo}"


class Cumplido(models.Model):
    """
    Cumplidos entregados por integrantes al completar asignaciones
    Al aprobar el cumplido, se acreditan los créditos VAVIR
    """
    ESTADO_CHOICES = [
        ('pendiente', 'Pendiente de Revisión'),
        ('aprobado', 'Aprobado'),
        ('rechazado', 'Rechazado'),
        ('revision', 'En Revisión'),
    ]
    
    asignacion = models.OneToOneField(
        AsignacionContrato,
        on_delete=models.CASCADE,
        related_name='cumplido'
    )
    
    # Entrega
    descripcion_trabajo = models.TextField(help_text="Descripción del trabajo realizado")
    evidencias = models.TextField(blank=True, help_text="Enlaces a evidencias, archivos adjuntos, etc.")
    fecha_entrega = models.DateTimeField(default=timezone.now)
    
    # Revisión
    estado = models.CharField(max_length=20, choices=ESTADO_CHOICES, default='pendiente', db_index=True)
    revisor = models.CharField(max_length=200, blank=True)
    fecha_revision = models.DateTimeField(null=True, blank=True)
    observaciones_revisor = models.TextField(blank=True)
    
    # Créditos
    creditos_aprobados = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        null=True,
        blank=True,
        help_text="Créditos VAVIR finalmente aprobados"
    )
    fecha_acreditacion = models.DateTimeField(
        null=True,
        blank=True,
        help_text="Fecha en que se acreditaron los créditos VAVIR"
    )
    
    class Meta:
        verbose_name = "Cumplido"
        verbose_name_plural = "Cumplidos"
        ordering = ['-fecha_entrega']
        indexes = [
            models.Index(fields=['estado', '-fecha_entrega']),
        ]
    
    def __str__(self):
        return f"Cumplido {self.asignacion.contrato.codigo} - {self.get_estado_display()}"
