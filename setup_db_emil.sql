-- Crear usuario y base de datos para EMIL (PostgreSQL)
-- Ajusta usuario/clave si ya existen en tu servidor

DO $$
BEGIN
    IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'emil_user') THEN
        CREATE ROLE emil_user LOGIN PASSWORD 'emil_pass';
    END IF;
END $$;

DO $$
BEGIN
    IF NOT EXISTS (SELECT 1 FROM pg_database WHERE datname = 'emil') THEN
        CREATE DATABASE emil OWNER emil_user;
    END IF;
END $$;

GRANT ALL PRIVILEGES ON DATABASE emil TO emil_user;
