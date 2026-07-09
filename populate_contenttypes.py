from django.contrib.contenttypes.management import create_contenttypes
from django.apps import apps

# Poblar content types para todas las apps
for app_config in apps.get_app_configs():
    create_contenttypes(app_config, verbosity=2)

print("\n✅ Content types y permisos creados")
