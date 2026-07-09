from __future__ import annotations

import os
from pathlib import Path

environ = __import__("environ")
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent.parent

ENV_FILE = os.getenv("EMIL_ENV_FILE", str(BASE_DIR / ".env"))
if os.path.exists(ENV_FILE):
    load_dotenv(ENV_FILE, override=False)
    environ.Env.read_env(ENV_FILE)

env = environ.Env(
    DEBUG=(bool, False),
)

SECRET_KEY = env("DJANGO_SECRET_KEY", default="dev-secret")
DEBUG = env.bool("DJANGO_DEBUG", default=True)
ALLOWED_HOSTS = env.list("DJANGO_ALLOWED_HOSTS", default=[])

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "usuarios",
    "emil",
    "emil.ut_administracion",
    "emil.ut_produccion",
    "emil.ut_soluciones",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "emil_runtime.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "templates"],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    }
]

WSGI_APPLICATION = "emil_runtime.wsgi.application"
ASGI_APPLICATION = "emil_runtime.asgi.application"

DB_ENGINE_EMIL = os.getenv("DB_ENGINE_EMIL", "django.db.backends.postgresql")
DB_HOST_EMIL = os.getenv("DB_HOST_EMIL", "")
DB_PORT_EMIL = os.getenv("DB_PORT_EMIL", "")
DB_NAME_EMIL = os.getenv("DB_NAME_EMIL", "")
DB_USER_EMIL = os.getenv("DB_USER_EMIL", "")
DB_PASSWORD_EMIL = os.getenv("DB_PASSWORD_EMIL", "")
DB_ENGINE_EMPRODEM = os.getenv("DB_ENGINE_EMPRODEM", "django.db.backends.postgresql")
DB_HOST_EMPRODEM = os.getenv("DB_HOST_EMPRODEM", "")
DB_PORT_EMPRODEM = os.getenv("DB_PORT_EMPRODEM", "")
DB_NAME_EMPRODEM = os.getenv("DB_NAME_EMPRODEM", "")
DB_USER_EMPRODEM = os.getenv("DB_USER_EMPRODEM", "")
DB_PASSWORD_EMPRODEM = os.getenv("DB_PASSWORD_EMPRODEM", "")

if all([DB_HOST_EMIL, DB_PORT_EMIL, DB_NAME_EMIL, DB_USER_EMIL, DB_PASSWORD_EMIL]):
    if not all([DB_HOST_EMPRODEM, DB_PORT_EMPRODEM, DB_NAME_EMPRODEM, DB_USER_EMPRODEM, DB_PASSWORD_EMPRODEM]):
        raise RuntimeError(
            "DB_EMPRODEM no configurado. Define DB_HOST_EMPRODEM, DB_PORT_EMPRODEM, DB_NAME_EMPRODEM, DB_USER_EMPRODEM, DB_PASSWORD_EMPRODEM en .env."
        )
    DATABASES = {
        "default": {
            "ENGINE": DB_ENGINE_EMIL,
            "HOST": DB_HOST_EMIL,
            "PORT": DB_PORT_EMIL,
            "NAME": DB_NAME_EMIL,
            "USER": DB_USER_EMIL,
            "PASSWORD": DB_PASSWORD_EMIL,
        },
        "emprodem": {
            "ENGINE": DB_ENGINE_EMPRODEM,
            "HOST": DB_HOST_EMPRODEM,
            "PORT": DB_PORT_EMPRODEM,
            "NAME": DB_NAME_EMPRODEM,
            "USER": DB_USER_EMPRODEM,
            "PASSWORD": DB_PASSWORD_EMPRODEM,
        }
    }
else:
    raise RuntimeError(
        "DB_EMIL no configurado. Define DB_HOST_EMIL, DB_PORT_EMIL, DB_NAME_EMIL, DB_USER_EMIL, DB_PASSWORD_EMIL en .env."
    )

AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

LANGUAGE_CODE = "es-co"
TIME_ZONE = "America/Bogota"
USE_I18N = True
USE_TZ = True

STATIC_URL = "/static/"
STATIC_ROOT = str(BASE_DIR / "staticfiles")
MEDIA_URL = "/media/"
MEDIA_ROOT = str(BASE_DIR / "media")

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

EMPRODEM_API_URL = os.getenv("EMPRODEM_API_URL", "")
COCOGUM_COLOMBIA_API_URL = os.getenv("COCOGUM_COLOMBIA_API_URL", "")
COCOGUM_CENTRAL_API_URL = os.getenv("COCOGUM_CENTRAL_API_URL", "")
EMIL_REALTIME_API_KEY = os.getenv("EMIL_REALTIME_API_KEY", "dev-emil-realtime-key")
EMPRODEM_PUBLIC_BASE_URL = os.getenv("EMPRODEM_PUBLIC_BASE_URL", "http://127.0.0.1:8022")
COCOGUM_PUBLIC_URL = os.getenv("COCOGUM_PUBLIC_URL", "https://cocogum.com.co")

# VAVIR: cuenta de servicio propia de esta app para emitir creditos via
# POST /m2m/acreditar (ver emil/vavir_client.py). NO es la cuenta de un afiliado.
VAVIR_SERVICE_URL = os.getenv("VAVIR_SERVICE_URL", "")
VAVIR_SERVICE_NUMERO_AFILIADO = os.getenv("VAVIR_SERVICE_NUMERO_AFILIADO", "")
VAVIR_SERVICE_PASSWORD = os.getenv("VAVIR_SERVICE_PASSWORD", "")

# WebAuthn / Passkeys (segundo factor "digital": Face ID, Windows Hello, huella
# segun el dispositivo). Ver usuarios/models.py (UsuarioPasskey).
PASSKEYS_RP_ID = os.getenv("PASSKEYS_RP_ID", "localhost")
PASSKEYS_RP_NAME = os.getenv("PASSKEYS_RP_NAME", "COCOGUM EMIL")
PASSKEYS_ORIGIN = os.getenv("PASSKEYS_ORIGIN", "http://127.0.0.1:8024")
PASSKEYS_CHALLENGE_TIMEOUT_SECONDS = int(os.getenv("PASSKEYS_CHALLENGE_TIMEOUT_SECONDS", "120"))
