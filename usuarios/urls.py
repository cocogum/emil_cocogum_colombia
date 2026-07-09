"""
URLs para vistas de templates HTML de usuarios (app EMIL autoinstalable).
"""
from django.urls import path
from usuarios import views

app_name = "usuarios_web"

urlpatterns = [
    path("registro/", views.registro_view, name="registro"),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("dashboard/", views.dashboard_accion_view, name="dashboard_accion"),
    path("perfil/", views.perfil_view, name="perfil"),
    path("vavir/", views.vavir_dashboard_view, name="vavir_dashboard"),
    path("passkeys/registro/opciones/", views.passkey_register_options, name="passkey_register_options"),
    path("passkeys/registro/verificar/", views.passkey_register_verify, name="passkey_register_verify"),
    path("passkeys/login/opciones/", views.passkey_auth_options, name="passkey_auth_options"),
    path("passkeys/login/verificar/", views.passkey_auth_verify, name="passkey_auth_verify"),
]
