import psycopg2

conn = psycopg2.connect(
    dbname='emil',
    user='cocogum',
    password='00++Gej++031954++gum',
    host='localhost',
    port='5432'
)

cursor = conn.cursor()
cursor.execute("""
    SELECT table_name 
    FROM information_schema.tables 
    WHERE table_schema = 'public' 
    AND table_name LIKE 'emil_%'
    ORDER BY table_name;
""")

print("Tablas EMIL en la base de datos:")
print("=" * 50)
for row in cursor.fetchall():
    print(f"  {row[0]}")

cursor.close()
conn.close()
