"""
Renombrar las tablas del Plan Neurona en la base de datos 'emil'
para que coincidan con los nombres que Django espera
"""
import psycopg2

conn = psycopg2.connect(
    dbname='emil',
    user='cocogum',
    password='00++Gej++031954++gum',
    host='localhost',
    port='5432'
)

cursor = conn.cursor()

print("=== Renombrando tablas del Plan Neurona ===\n")

try:
    # Renombrar tablas
    print("1. Renombrando emil_planneuproducto → emil_planneuronaproducto...")
    cursor.execute("ALTER TABLE emil_planneuproducto RENAME TO emil_planneuronaproducto;")
    print("   ✓ Completado")
    
    print("2. Renombrando emil_planneuasesor → emil_planneuronaasesor...")
    cursor.execute("ALTER TABLE emil_planneuasesor RENAME TO emil_planneuronaasesor;")
    print("   ✓ Completado")
    
    print("3. Renombrando emil_planneuproductor → emil_planneuronaproductor...")
    cursor.execute("ALTER TABLE emil_planneuproductor RENAME TO emil_planneuronaproductor;")
    print("   ✓ Completado")
    
    conn.commit()
    
    # Verificar
    cursor.execute("""
        SELECT table_name 
        FROM information_schema.tables 
        WHERE table_schema = 'public' 
        AND table_name LIKE 'emil_planneurona%' 
        ORDER BY table_name;
    """)
    
    tables = cursor.fetchall()
    
    print("\n=== Tablas renombradas exitosamente ===\n")
    for table in tables:
        print(f"  ✓ {table[0]}")
    
    print("\n✅ ¡Renombrado completado! Las vistas ahora deberían funcionar.")
    
except Exception as e:
    conn.rollback()
    print(f"\n❌ Error: {e}")
    raise
finally:
    cursor.close()
    conn.close()
