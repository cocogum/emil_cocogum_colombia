from django.db import connection

cursor = connection.cursor()

print("\nCreando tablas de Unidades de Trabajo...\n")

# UnidadTrabajo
cursor.execute("""
CREATE TABLE IF NOT EXISTS emil_unidadtrabajo (
    id serial PRIMARY KEY,
    codigo varchar(50) UNIQUE NOT NULL,
    nombre varchar(20) UNIQUE NOT NULL CHECK (nombre IN ('soluciones', 'administracion', 'produccion')),
    descripcion text DEFAULT '',
    responsable varchar(200) DEFAULT '',
    activa boolean NOT NULL DEFAULT true,
    fecha_creacion timestamp with time zone NOT NULL,
    fecha_modificacion timestamp with time zone NOT NULL
);
""")
print("✅ emil_unidadtrabajo")

# GrupoUT
cursor.execute("""
CREATE TABLE IF NOT EXISTS emil_grupout (
    id serial PRIMARY KEY,
    unidad_trabajo_id integer NOT NULL REFERENCES emil_unidadtrabajo(id) DEFERRABLE INITIALLY DEFERRED,
    nombre varchar(200) NOT NULL,
    codigo varchar(50) UNIQUE NOT NULL,
    descripcion text DEFAULT '',
    activo boolean NOT NULL DEFAULT true,
    orden integer NOT NULL DEFAULT 0,
    fecha_creacion timestamp with time zone NOT NULL,
    UNIQUE (unidad_trabajo_id, nombre)
);
""")
print("✅ emil_grupout")

cursor.execute("CREATE INDEX IF NOT EXISTS emil_grupout_unidad_trabajo_id_idx ON emil_grupout(unidad_trabajo_id);")
cursor.execute("CREATE INDEX IF NOT EXISTS emil_grupout_activo_idx ON emil_grupout(activo);")

# IntegranteUT
cursor.execute("""
CREATE TABLE IF NOT EXISTS emil_integranteut (
    id serial PRIMARY KEY,
    codigo_familiar varchar(50) NOT NULL,
    nombre_completo varchar(200) NOT NULL,
    documento varchar(50) DEFAULT '',
    telefono varchar(50) DEFAULT '',
    email varchar(254) DEFAULT '',
    unidad_trabajo_id integer NOT NULL REFERENCES emil_unidadtrabajo(id) DEFERRABLE INITIALLY DEFERRED,
    grupo_id integer REFERENCES emil_grupout(id) DEFERRABLE INITIALLY DEFERRED,
    estado varchar(20) NOT NULL DEFAULT 'activo' CHECK (estado IN ('activo', 'inactivo', 'suspendido')),
    competencias text DEFAULT '',
    creditos_vavir decimal(12, 2) NOT NULL DEFAULT 0,
    fecha_ingreso date NOT NULL,
    fecha_creacion timestamp with time zone NOT NULL,
    fecha_modificacion timestamp with time zone NOT NULL
);
""")
print("✅ emil_integranteut")

cursor.execute("CREATE INDEX IF NOT EXISTS emil_integranteut_codigo_familiar_ut_idx ON emil_integranteut(codigo_familiar, unidad_trabajo_id);")
cursor.execute("CREATE INDEX IF NOT EXISTS emil_integranteut_estado_idx ON emil_integranteut(estado);")
cursor.execute("CREATE INDEX IF NOT EXISTS emil_integranteut_grupo_id_idx ON emil_integranteut(grupo_id);")
cursor.execute("CREATE INDEX IF NOT EXISTS emil_integranteut_unidad_trabajo_id_idx ON emil_integranteut(unidad_trabajo_id);")

# Contrato
cursor.execute("""
CREATE TABLE IF NOT EXISTS emil_contrato (
    id serial PRIMARY KEY,
    codigo varchar(100) UNIQUE NOT NULL,
    titulo varchar(200) NOT NULL,
    descripcion text NOT NULL,
    tipo varchar(20) NOT NULL DEFAULT 'comercial' CHECK (tipo IN ('comercial', 'produccion', 'servicio', 'consultoria', 'otro')),
    unidad_trabajo_id integer NOT NULL REFERENCES emil_unidadtrabajo(id) DEFERRABLE INITIALLY DEFERRED,
    valor_total decimal(15, 2) NOT NULL,
    creditos_vavir_total decimal(12, 2) NOT NULL,
    fecha_inicio date NOT NULL,
    fecha_fin date NOT NULL,
    fecha_recepcion timestamp with time zone NOT NULL,
    estado varchar(20) NOT NULL DEFAULT 'pendiente' CHECK (estado IN ('pendiente', 'asignado', 'en_proceso', 'completado', 'cancelado')),
    cliente varchar(200) DEFAULT '',
    observaciones text DEFAULT '',
    fecha_creacion timestamp with time zone NOT NULL,
    fecha_modificacion timestamp with time zone NOT NULL
);
""")
print("✅ emil_contrato")

cursor.execute("CREATE INDEX IF NOT EXISTS emil_contrato_estado_fecha_idx ON emil_contrato(estado, fecha_recepcion DESC);")
cursor.execute("CREATE INDEX IF NOT EXISTS emil_contrato_unidad_trabajo_estado_idx ON emil_contrato(unidad_trabajo_id, estado);")
cursor.execute("CREATE INDEX IF NOT EXISTS emil_contrato_unidad_trabajo_id_idx ON emil_contrato(unidad_trabajo_id);")

# AsignacionContrato
cursor.execute("""
CREATE TABLE IF NOT EXISTS emil_asignacioncontrato (
    id serial PRIMARY KEY,
    contrato_id integer NOT NULL REFERENCES emil_contrato(id) DEFERRABLE INITIALLY DEFERRED,
    integrante_id integer NOT NULL REFERENCES emil_integranteut(id) DEFERRABLE INITIALLY DEFERRED,
    grupo_id integer NOT NULL REFERENCES emil_grupout(id) DEFERRABLE INITIALLY DEFERRED,
    porcentaje_participacion decimal(5, 2) NOT NULL DEFAULT 100.00,
    creditos_vavir_asignados decimal(12, 2) NOT NULL,
    estado varchar(20) NOT NULL DEFAULT 'asignado' CHECK (estado IN ('asignado', 'aceptado', 'en_proceso', 'completado', 'rechazado')),
    fecha_asignacion timestamp with time zone NOT NULL,
    fecha_aceptacion timestamp with time zone,
    fecha_inicio timestamp with time zone,
    fecha_entrega timestamp with time zone,
    notas_asignacion text DEFAULT '',
    notas_integrante text DEFAULT ''
);
""")
print("✅ emil_asignacioncontrato")

cursor.execute("CREATE INDEX IF NOT EXISTS emil_asignacioncontrato_integrante_estado_idx ON emil_asignacioncontrato(integrante_id, estado);")
cursor.execute("CREATE INDEX IF NOT EXISTS emil_asignacioncontrato_contrato_estado_idx ON emil_asignacioncontrato(contrato_id, estado);")
cursor.execute("CREATE INDEX IF NOT EXISTS emil_asignacioncontrato_estado_fecha_idx ON emil_asignacioncontrato(estado, fecha_asignacion DESC);")
cursor.execute("CREATE INDEX IF NOT EXISTS emil_asignacioncontrato_contrato_id_idx ON emil_asignacioncontrato(contrato_id);")
cursor.execute("CREATE INDEX IF NOT EXISTS emil_asignacioncontrato_integrante_id_idx ON emil_asignacioncontrato(integrante_id);")
cursor.execute("CREATE INDEX IF NOT EXISTS emil_asignacioncontrato_grupo_id_idx ON emil_asignacioncontrato(grupo_id);")

# Cumplido
cursor.execute("""
CREATE TABLE IF NOT EXISTS emil_cumplido (
    id serial PRIMARY KEY,
    asignacion_id integer UNIQUE NOT NULL REFERENCES emil_asignacioncontrato(id) DEFERRABLE INITIALLY DEFERRED,
    descripcion_trabajo text NOT NULL,
    evidencias text DEFAULT '',
    fecha_entrega timestamp with time zone NOT NULL,
    estado varchar(20) NOT NULL DEFAULT 'pendiente' CHECK (estado IN ('pendiente', 'aprobado', 'rechazado', 'revision')),
    revisor varchar(200) DEFAULT '',
    fecha_revision timestamp with time zone,
    observaciones_revisor text DEFAULT '',
    creditos_aprobados decimal(12, 2),
    fecha_acreditacion timestamp with time zone
);
""")
print("✅ emil_cumplido")

cursor.execute("CREATE INDEX IF NOT EXISTS emil_cumplido_estado_fecha_idx ON emil_cumplido(estado, fecha_entrega DESC);")
cursor.execute("CREATE INDEX IF NOT EXISTS emil_cumplido_asignacion_id_idx ON emil_cumplido(asignacion_id);")

connection.commit()
print("\n✅ Todas las tablas de UTs y contratos creadas exitosamente\n")
