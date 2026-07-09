# EMIL Standalone (COCOGUM Colombia)

App independiente para la EMIL (Empresa para la Manufactura, Integración y Logística). Esta app se comunica con:
- EMPRODEM
- COCOGUM Colombia
- COCOGUM Central

## Versiones objetivo
- Python 3.13.7
- Django 5.2.5
- PostgreSQL 17.5

## Estructura institucional (definitiva)

**Asamblea General de EMIL**
- Conformada por las empresas familiares integrantes.
- Elige líderes y suplentes de las 3 Unidades de Trabajo.

**Gerencia colegiada**
- 3 líderes de las Unidades de Trabajo.
- Sus suplentes representan a la EMIL en la Asamblea de EMPRODEM.

**Junta Directiva (9 miembros)**
- 3 líderes de unidad
- 3 suplentes
- 3 delegados directos de la Asamblea

## Unidades de Trabajo (3 secciones)
1. Administración
2. Producción
3. Soluciones

Cada unidad coordina equipos especializados por área de actividad.

## Inicio rápido (modo standalone)
1. Crear el archivo .env desde .env.example (BD propia obligatoria)
	- Este proyecto usa python-dotenv, por lo que las variables se cargan desde .env
	- Si no existe DATABASE_URL, la app no inicia (standalone con BD propia)
2. Instalar dependencias (con constraints para sincronizar versiones)
	- pip install -r requirements.txt -c constraints.txt
3. Ejecutar migraciones
4. Iniciar servidor (puerto recomendado: 8024)

## PostgreSQL local (BD separada)
- Levanta tu servicio PostgreSQL local en el puerto **5544**.
- Crea usuario y base de datos con los scripts:
  - setup_db_emil.sql
  - setup_local_pg_emil.ps1 (requiere psql en PATH)
- Para crear el servicio PostgreSQL separado (cluster dedicado):
	- create_pg_service_emil.ps1
- Ajusta DATABASE_URL en .env si cambias credenciales/puerto.

## Docker (autoinstalable)
- Usa docker-compose.yml para levantar EMIL + Postgres
- La app queda con su propia base de datos y comunica por API con EMPRODEM y COCOGUM
- El puerto de Postgres en el host es **5544** (5432 y 5433 están ocupados)

