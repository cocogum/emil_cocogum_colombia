import psycopg2

conn = psycopg2.connect(
    host='localhost',
    port=5432,
    database='emil',
    user='cocogum',
    password='cocogum++'
)

cursor = conn.cursor()

# Lista de tablas críticas
critical_tables = [
    'django_session',
    'auth_user',
    'django_content_type',
    'auth_permission',
    'django_admin_log',
    'emil_anunciotiendavirtual',
    'emil_oportunidadnegocio',
    'emil_planneuproducto',
    'emil_planneuasesor',
    'emil_planneuproductor'
]

print("\n=== Verificación de tablas críticas ===\n")
for table in critical_tables:
    cursor.execute("""
        SELECT EXISTS (
            SELECT FROM information_schema.tables 
            WHERE table_schema = 'public' 
            AND table_name = %s
        );
    """, (table,))
    exists = cursor.fetchone()[0]
    status = "✅ Existe" if exists else "❌ No existe"
    print(f"{table}: {status}")

conn.close()
print("\n=== Verificación completada ===")
