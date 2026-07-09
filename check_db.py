import psycopg2

try:
    conn = psycopg2.connect(
        host='localhost',
        port=5432,
        dbname='emil',
        user='cocogum',
        password='00++Gej++031954++gum'
    )
    cursor = conn.cursor()
    cursor.execute("SELECT table_name FROM information_schema.tables WHERE table_schema = 'public' ORDER BY table_name")
    tables = cursor.fetchall()
    print("Tablas en la base de datos 'emil':")
    for table in tables:
        print(f"  - {table[0]}")
    print(f"\nTotal: {len(tables)} tablas")
    
    # Verificar específicamente django_session
    cursor.execute("SELECT COUNT(*) FROM information_schema.tables WHERE table_schema = 'public' AND table_name = 'django_session'")
    exists = cursor.fetchone()[0]
    print(f"\nTabla django_session existe: {'Sí' if exists else 'No'}")
    
    conn.close()
except Exception as e:
    print(f"Error: {e}")
