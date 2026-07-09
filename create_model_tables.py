from django.db import connection

cursor = connection.cursor()

# AnuncioTiendaVirtual
cursor.execute("""
CREATE TABLE IF NOT EXISTS emil_anunciotiendavirtual (
    id serial PRIMARY KEY,
    categoria varchar(50) NOT NULL,
    titulo varchar(200) NOT NULL,
    descripcion text NOT NULL,
    precio decimal(10, 2),
    imagen varchar(100),
    contacto varchar(100) NOT NULL,
    activo boolean NOT NULL DEFAULT true,
    destacado boolean NOT NULL DEFAULT false,
    fecha_creacion timestamp with time zone NOT NULL,
    fecha_modificacion timestamp with time zone NOT NULL
);
""")

cursor.execute("CREATE INDEX IF NOT EXISTS emil_anunciotiendavirtual_categoria_idx ON emil_anunciotiendavirtual(categoria);")
cursor.execute("CREATE INDEX IF NOT EXISTS emil_anunciotiendavirtual_activo_idx ON emil_anunciotiendavirtual(activo);")
cursor.execute("CREATE INDEX IF NOT EXISTS emil_anunciotiendavirtual_destacado_idx ON emil_anunciotiendavirtual(destacado);")

# OportunidadNegocio
cursor.execute("""
CREATE TABLE IF NOT EXISTS emil_oportunidadnegocio (
    id serial PRIMARY KEY,
    tipo varchar(50) NOT NULL,
    titulo varchar(200) NOT NULL,
    descripcion text NOT NULL,
    monto_inversion decimal(12, 2),
    retorno_esperado varchar(100),
    plazo varchar(100),
    contacto varchar(100) NOT NULL,
    activa boolean NOT NULL DEFAULT true,
    destacada boolean NOT NULL DEFAULT false,
    fecha_publicacion timestamp with time zone NOT NULL,
    fecha_vencimiento date,
    fecha_creacion timestamp with time zone NOT NULL,
    fecha_modificacion timestamp with time zone NOT NULL
);
""")

cursor.execute("CREATE INDEX IF NOT EXISTS emil_oportunidadnegocio_tipo_idx ON emil_oportunidadnegocio(tipo);")
cursor.execute("CREATE INDEX IF NOT EXISTS emil_oportunidadnegocio_activa_idx ON emil_oportunidadnegocio(activa);")
cursor.execute("CREATE INDEX IF NOT EXISTS emil_oportunidadnegocio_destacada_idx ON emil_oportunidadnegocio(destacada);")

# PlanNeuronaProducto
cursor.execute("""
CREATE TABLE IF NOT EXISTS emil_planneuproducto (
    id serial PRIMARY KEY,
    nombre varchar(200) NOT NULL,
    descripcion text NOT NULL,
    precio decimal(10, 2) NOT NULL,
    imagen varchar(100),
    fila varchar(1) NOT NULL CHECK (fila IN ('A', 'B', 'C', 'D')),
    columna integer NOT NULL CHECK (columna >= 1 AND columna <= 4),
    pagina integer NOT NULL DEFAULT 1,
    activo boolean NOT NULL DEFAULT true,
    orden integer NOT NULL DEFAULT 0,
    fecha_creacion timestamp with time zone NOT NULL,
    fecha_modificacion timestamp with time zone NOT NULL,
    UNIQUE (fila, columna, pagina)
);
""")

cursor.execute("CREATE INDEX IF NOT EXISTS emil_planneuproducto_fila_idx ON emil_planneuproducto(fila);")
cursor.execute("CREATE INDEX IF NOT EXISTS emil_planneuproducto_columna_idx ON emil_planneuproducto(columna);")
cursor.execute("CREATE INDEX IF NOT EXISTS emil_planneuproducto_pagina_idx ON emil_planneuproducto(pagina);")
cursor.execute("CREATE INDEX IF NOT EXISTS emil_planneuproducto_activo_idx ON emil_planneuproducto(activo);")

# PlanNeuronaAsesor
cursor.execute("""
CREATE TABLE IF NOT EXISTS emil_planneuasesor (
    id serial PRIMARY KEY,
    nombre varchar(200) NOT NULL,
    especialidad varchar(200) NOT NULL,
    descripcion text NOT NULL,
    foto varchar(100),
    contacto varchar(100) NOT NULL,
    activo boolean NOT NULL DEFAULT true,
    orden integer NOT NULL DEFAULT 0,
    fecha_creacion timestamp with time zone NOT NULL,
    fecha_modificacion timestamp with time zone NOT NULL
);
""")

cursor.execute("CREATE INDEX IF NOT EXISTS emil_planneuasesor_activo_idx ON emil_planneuasesor(activo);")
cursor.execute("CREATE INDEX IF NOT EXISTS emil_planneuasesor_orden_idx ON emil_planneuasesor(orden);")

# PlanNeuronaProductor
cursor.execute("""
CREATE TABLE IF NOT EXISTS emil_planneuproductor (
    id serial PRIMARY KEY,
    nombre varchar(200) NOT NULL,
    tipo_produccion varchar(100) NOT NULL,
    descripcion text NOT NULL,
    foto varchar(100),
    ubicacion varchar(200),
    contacto varchar(100) NOT NULL,
    activo boolean NOT NULL DEFAULT true,
    orden integer NOT NULL DEFAULT 0,
    fecha_creacion timestamp with time zone NOT NULL,
    fecha_modificacion timestamp with time zone NOT NULL
);
""")

cursor.execute("CREATE INDEX IF NOT EXISTS emil_planneuproductor_activo_idx ON emil_planneuproductor(activo);")
cursor.execute("CREATE INDEX IF NOT EXISTS emil_planneuproductor_orden_idx ON emil_planneuproductor(orden);")

connection.commit()
print("\n✅ Tablas de modelos creadas")
