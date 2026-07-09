import psycopg2

conn = psycopg2.connect(
    dbname='emil',
    user='cocogum',
    password='00++Gej++031954++gum',
    host='localhost',
    port='5432'
)

cursor = conn.cursor()

# Verificar tablas emil_plan*
cursor.execute("""
    SELECT table_name 
    FROM information_schema.tables 
    WHERE table_schema = 'public' 
    AND table_name LIKE 'emil_plan%' 
    ORDER BY table_name;
""")

tables = cursor.fetchall()

print("=== Tablas Plan Neurona en base de datos 'emil' ===\n")
if tables:
    for table in tables:
        print(f"  ✓ {table[0]}")
else:
    print("  ❌ No existen tablas emil_plan*")
    print("\n  Las tablas necesarias son:")
    print("    - emil_planneuronaproducto")
    print("    - emil_planneuronaasesor")
    print("    - emil_planneuronaproductor")

cursor.close()
conn.close()
