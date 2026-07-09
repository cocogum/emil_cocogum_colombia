"""ASGI config for EMIL runtime."""

import os
from django.core.asgi import get_asgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "emil_runtime.settings.local")

application = get_asgi_application()
