from django.db import connection

cursor = connection.cursor()

# Django content types
cursor.execute("""
CREATE TABLE IF NOT EXISTS django_content_type (
    id serial PRIMARY KEY,
    app_label varchar(100) NOT NULL,
    model varchar(100) NOT NULL,
    UNIQUE (app_label, model)
);
""")

# Django permissions
cursor.execute("""
CREATE TABLE IF NOT EXISTS auth_permission (
    id serial PRIMARY KEY,
    content_type_id integer NOT NULL REFERENCES django_content_type(id) DEFERRABLE INITIALLY DEFERRED,
    codename varchar(100) NOT NULL,
    name varchar(255) NOT NULL,
    UNIQUE (content_type_id, codename)
);
""")

# Django groups
cursor.execute("""
CREATE TABLE IF NOT EXISTS auth_group (
    id serial PRIMARY KEY,
    name varchar(150) NOT NULL UNIQUE
);
""")

# Django group permissions
cursor.execute("""
CREATE TABLE IF NOT EXISTS auth_group_permissions (
    id bigserial PRIMARY KEY,
    group_id integer NOT NULL REFERENCES auth_group(id) DEFERRABLE INITIALLY DEFERRED,
    permission_id integer NOT NULL REFERENCES auth_permission(id) DEFERRABLE INITIALLY DEFERRED,
    UNIQUE (group_id, permission_id)
);
""")

# Django user groups
cursor.execute("""
CREATE TABLE IF NOT EXISTS auth_user_groups (
    id bigserial PRIMARY KEY,
    user_id integer NOT NULL REFERENCES auth_user(id) DEFERRABLE INITIALLY DEFERRED,
    group_id integer NOT NULL REFERENCES auth_group(id) DEFERRABLE INITIALLY DEFERRED,
    UNIQUE (user_id, group_id)
);
""")

# Django user permissions
cursor.execute("""
CREATE TABLE IF NOT EXISTS auth_user_user_permissions (
    id bigserial PRIMARY KEY,
    user_id integer NOT NULL REFERENCES auth_user(id) DEFERRABLE INITIALLY DEFERRED,
    permission_id integer NOT NULL REFERENCES auth_permission(id) DEFERRABLE INITIALLY DEFERRED,
    UNIQUE (user_id, permission_id)
);
""")

# Django admin log
cursor.execute("""
CREATE TABLE IF NOT EXISTS django_admin_log (
    id serial PRIMARY KEY,
    action_time timestamp with time zone NOT NULL,
    object_id text,
    object_repr varchar(200) NOT NULL,
    change_message text NOT NULL,
    content_type_id integer REFERENCES django_content_type(id) DEFERRABLE INITIALLY DEFERRED,
    user_id integer NOT NULL REFERENCES auth_user(id) DEFERRABLE INITIALLY DEFERRED,
    action_flag smallint NOT NULL CHECK (action_flag >= 0)
);
""")

# Crear índices
cursor.execute("CREATE INDEX IF NOT EXISTS auth_permission_content_type_id_idx ON auth_permission(content_type_id);")
cursor.execute("CREATE INDEX IF NOT EXISTS auth_group_permissions_group_id_idx ON auth_group_permissions(group_id);")
cursor.execute("CREATE INDEX IF NOT EXISTS auth_group_permissions_permission_id_idx ON auth_group_permissions(permission_id);")
cursor.execute("CREATE INDEX IF NOT EXISTS auth_user_groups_user_id_idx ON auth_user_groups(user_id);")
cursor.execute("CREATE INDEX IF NOT EXISTS auth_user_groups_group_id_idx ON auth_user_groups(group_id);")
cursor.execute("CREATE INDEX IF NOT EXISTS auth_user_user_permissions_user_id_idx ON auth_user_user_permissions(user_id);")
cursor.execute("CREATE INDEX IF NOT EXISTS auth_user_user_permissions_permission_id_idx ON auth_user_user_permissions(permission_id);")
cursor.execute("CREATE INDEX IF NOT EXISTS django_admin_log_content_type_id_idx ON django_admin_log(content_type_id);")
cursor.execute("CREATE INDEX IF NOT EXISTS django_admin_log_user_id_idx ON django_admin_log(user_id);")

connection.commit()
print("\n✅ Tablas de auth y admin creadas")
