from django.db import connection

cursor = connection.cursor()

# Crear tablas de Django manualmente
sqls = [
    """
    CREATE TABLE IF NOT EXISTS django_session (
        session_key varchar(40) NOT NULL PRIMARY KEY,
        session_data text NOT NULL,
        expire_date timestamp with time zone NOT NULL
    );
    """,
    """
    CREATE INDEX IF NOT EXISTS django_session_expire_date_idx ON django_session(expire_date);
    """,
    """
    CREATE TABLE IF NOT EXISTS auth_user (
        id serial PRIMARY KEY,
        password varchar(128) NOT NULL,
        last_login timestamp with time zone NULL,
        is_superuser boolean NOT NULL,
        username varchar(150) NOT NULL UNIQUE,
        first_name varchar(150) NOT NULL,
        last_name varchar(150) NOT NULL,
        email varchar(254) NOT NULL,
        is_staff boolean NOT NULL,
        is_active boolean NOT NULL,
        date_joined timestamp with time zone NOT NULL
    );
    """,
]

for sql in sqls:
    try:
        cursor.execute(sql)
        print(f"✓ Ejecutado")
    except Exception as e:
        print(f"✗ Error: {e}")

connection.commit()
print("\n✅ Tablas básicas creadas")
