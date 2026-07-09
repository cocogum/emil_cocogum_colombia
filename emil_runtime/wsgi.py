"""WSGI config for EMIL runtime."""

import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "emil_runtime.settings.local")

application = get_wsgi_application()
