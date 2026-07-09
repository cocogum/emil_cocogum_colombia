from django.db import connection

cursor = connection.cursor()

# Agregar columnas faltantes a AnuncioTiendaVirtual
cursor.execute("""
ALTER TABLE emil_anunciotiendavirtual 
ADD COLUMN IF NOT EXISTS anunciante varchar(200) NOT NULL DEFAULT 'Sin especificar',
ADD COLUMN IF NOT EXISTS contacto_telefono varchar(50) DEFAULT '',
ADD COLUMN IF NOT EXISTS contacto_email varchar(254) DEFAULT '';
""")

# Agregar columnas faltantes a OportunidadNegocio
cursor.execute("""
ALTER TABLE emil_oportunidadnegocio 
ADD COLUMN IF NOT EXISTS categoria varchar(50),
ADD COLUMN IF NOT EXISTS empresa varchar(200),
ADD COLUMN IF NOT EXISTS contacto_nombre varchar(200),
ADD COLUMN IF NOT EXISTS contacto_telefono varchar(50),
ADD COLUMN IF NOT EXISTS contacto_email varchar(254),
ADD COLUMN IF NOT EXISTS ubicacion varchar(200);
""")

# Eliminar columna 'contacto' que no existe en el modelo
cursor.execute("""
ALTER TABLE emil_anunciotiendavirtual DROP COLUMN IF EXISTS contacto;
""")

cursor.execute("""
ALTER TABLE emil_oportunidadnegocio DROP COLUMN IF EXISTS contacto;
""")

connection.commit()
print("\n✅ Columnas actualizadas correctamente")
