from emil.models import UnidadTrabajo, GrupoUT
from django.utils import timezone

print("\nCreando Unidades de Trabajo iniciales...\n")

# Crear las 3 UTs
ut_soluciones, created = UnidadTrabajo.objects.get_or_create(
    nombre='soluciones',
    defaults={
        'codigo': 'UT-SOL-001',
        'descripcion': 'Unidad de Trabajo encargada de soluciones comerciales, tecnológicas y de negocio para la comunidad EMIL.',
        'responsable': 'Por definir',
    }
)
if created:
    print("✅ UT Soluciones creada")
else:
    print("ℹ️  UT Soluciones ya existe")

ut_admin, created = UnidadTrabajo.objects.get_or_create(
    nombre='administracion',
    defaults={
        'codigo': 'UT-ADM-001',
        'descripcion': 'Unidad de Trabajo encargada de administración, gestión financiera y recursos humanos.',
        'responsable': 'Por definir',
    }
)
if created:
    print("✅ UT Administración creada")
else:
    print("ℹ️  UT Administración ya existe")

ut_prod, created = UnidadTrabajo.objects.get_or_create(
    nombre='produccion',
    defaults={
        'codigo': 'UT-PRO-001',
        'descripcion': 'Unidad de Trabajo encargada de producción, manufactura y desarrollo de productos.',
        'responsable': 'Por definir',
    }
)
if created:
    print("✅ UT Producción creada")
else:
    print("ℹ️  UT Producción ya existe")

print("\nCreando grupos iniciales para cada UT...\n")

# Crear grupos de ejemplo para UT Soluciones
grupos_soluciones = [
    {'codigo': 'SOL-GRP-A', 'nombre': 'Grupo Alpha', 'descripcion': 'Grupo especializado en desarrollo web y aplicaciones'},
    {'codigo': 'SOL-GRP-B', 'nombre': 'Grupo Beta', 'descripcion': 'Grupo especializado en consultoría de negocios'},
]

for i, grupo_data in enumerate(grupos_soluciones, 1):
    grupo, created = GrupoUT.objects.get_or_create(
        codigo=grupo_data['codigo'],
        defaults={
            'unidad_trabajo': ut_soluciones,
            'nombre': grupo_data['nombre'],
            'descripcion': grupo_data['descripcion'],
            'orden': i,
        }
    )
    if created:
        print(f"  ✅ {grupo_data['nombre']} (Soluciones)")

# Crear grupos para UT Administración
grupos_admin = [
    {'codigo': 'ADM-GRP-A', 'nombre': 'Grupo Financiero', 'descripcion': 'Gestión financiera y contable'},
    {'codigo': 'ADM-GRP-B', 'nombre': 'Grupo RRHH', 'descripcion': 'Recursos humanos y nómina'},
]

for i, grupo_data in enumerate(grupos_admin, 1):
    grupo, created = GrupoUT.objects.get_or_create(
        codigo=grupo_data['codigo'],
        defaults={
            'unidad_trabajo': ut_admin,
            'nombre': grupo_data['nombre'],
            'descripcion': grupo_data['descripcion'],
            'orden': i,
        }
    )
    if created:
        print(f"  ✅ {grupo_data['nombre']} (Administración)")

# Crear grupos para UT Producción
grupos_prod = [
    {'codigo': 'PRO-GRP-A', 'nombre': 'Grupo Manufactura', 'descripcion': 'Producción y ensamblaje'},
    {'codigo': 'PRO-GRP-B', 'nombre': 'Grupo Calidad', 'descripcion': 'Control de calidad y certificación'},
]

for i, grupo_data in enumerate(grupos_prod, 1):
    grupo, created = GrupoUT.objects.get_or_create(
        codigo=grupo_data['codigo'],
        defaults={
            'unidad_trabajo': ut_prod,
            'nombre': grupo_data['nombre'],
            'descripcion': grupo_data['descripcion'],
            'orden': i,
        }
    )
    if created:
        print(f"  ✅ {grupo_data['nombre']} (Producción)")

print("\n✅ Estructura inicial de UTs y Grupos creada")
print(f"\nTotal UTs: {UnidadTrabajo.objects.count()}")
print(f"Total Grupos: {GrupoUT.objects.count()}")
