"""
Modelos de Usuarios/Autenticacion para esta EMIL (app autoinstalable).

Este archivo debe mantenerse identico (mismo esquema) al usado por el
monolito cocogum_colombia (cocogum_colombia/usuarios/models.py), que se
conecta a esta misma base de datos via el alias "emil". Registrarse aqui o
desde el monolito produce filas en la misma tabla.
"""
from __future__ import annotations

from django.contrib.auth.hashers import check_password, make_password
from django.db import models
from django.utils import timezone


class TipoUsuario(models.TextChoices):
    """Ciclo de pertenencia de una persona dentro de COCOGUM.

    Ver REDES_EMPRESAS_RELACIONES.md: invitado -> afiliado -> asociado ->
    socio_emprodem.
    """

    INVITADO = "invitado", "Invitado"
    AFILIADO = "afiliado", "Afiliado"
    ASOCIADO = "asociado", "Asociado"
    SOCIO_EMPRODEM = "socio_emprodem", "Socio EMPRODEM"


class Usuario(models.Model):
    """Usuario/persona de esta EMIL. Autenticacion propia (no usa
    django.contrib.auth.User): password hasheado con los hashers de Django,
    mas WebAuthn (passkeys) como segundo factor opcional."""

    username = models.CharField(max_length=150, unique=True)
    email = models.EmailField(blank=True, default="")
    celular = models.CharField(max_length=30, unique=True)
    password = models.CharField(max_length=128, blank=True, default="")

    nombres = models.CharField(max_length=160, blank=True, default="")
    primer_apellido = models.CharField(max_length=120, blank=True, default="")
    segundo_apellido = models.CharField(max_length=120, blank=True, default="")

    codigo_departamento = models.CharField(max_length=20, blank=True, default="")
    codigo_municipio = models.CharField(max_length=20, blank=True, default="")
    coordenadas_lat = models.DecimalField(max_digits=10, decimal_places=6, null=True, blank=True)
    coordenadas_lon = models.DecimalField(max_digits=10, decimal_places=6, null=True, blank=True)

    tipo_usuario = models.CharField(
        max_length=20, choices=TipoUsuario.choices, default=TipoUsuario.INVITADO, db_index=True
    )

    # Vinculo con la Familia EFAM y con el numero_afiliado propio de EMIL
    # (identico al usado en efam.models.MiembroFamilia y en VAVIR).
    codigo_efam = models.CharField(max_length=16, blank=True, default="", db_index=True)
    cep = models.CharField(max_length=10, blank=True, default="", db_index=True)
    puede_usar_vavir = models.BooleanField(default=False)

    is_active = models.BooleanField(default=True)
    last_login = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = "usuarios_usuario"
        verbose_name = "Usuario"
        verbose_name_plural = "Usuarios"

    def __str__(self) -> str:  # pragma: no cover
        return self.get_full_name() or self.username

    def get_full_name(self) -> str:
        partes = [self.nombres, self.primer_apellido, self.segundo_apellido]
        return " ".join(p for p in partes if p).strip()

    def set_password(self, raw_password: str) -> None:
        self.password = make_password(raw_password)

    def check_password(self, raw_password: str) -> bool:
        return check_password(raw_password, self.password)


class UsuarioPasskey(models.Model):
    """Credencial WebAuthn (passkey) registrada por un Usuario. Permite
    segundo factor "digital" via biometria de plataforma (Face ID, Windows
    Hello, huella) sin que el servidor almacene ningun dato biometrico: solo
    la llave publica FIDO2."""

    user = models.ForeignKey(Usuario, on_delete=models.CASCADE, related_name="passkeys")
    username = models.CharField(max_length=150, blank=True, default="")

    credential_id = models.CharField(max_length=255, unique=True)
    public_key = models.TextField()
    sign_count = models.BigIntegerField(default=0)
    transports = models.JSONField(default=list, blank=True)
    user_handle = models.CharField(max_length=255, blank=True, default="")
    device_name = models.CharField(max_length=120, blank=True, default="")

    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    last_used_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        db_table = "usuarios_passkey"
        verbose_name = "Passkey (WebAuthn)"
        verbose_name_plural = "Passkeys (WebAuthn)"
        indexes = [models.Index(fields=["user", "is_active"])]

    def __str__(self) -> str:  # pragma: no cover
        return f"Passkey de {self.username or self.user_id} ({self.credential_id[:12]}…)"


class UsuarioPasskeyChallenge(models.Model):
    """Challenge WebAuthn temporal (registro o autenticacion). Se borra al
    consumirse o al expirar (ver `is_expired`)."""

    PURPOSE_REGISTRATION = "registration"
    PURPOSE_AUTHENTICATION = "authentication"
    PURPOSE_CHOICES = (
        (PURPOSE_REGISTRATION, "Registro"),
        (PURPOSE_AUTHENTICATION, "Autenticación"),
    )

    user = models.ForeignKey(Usuario, on_delete=models.CASCADE, related_name="passkey_challenges")
    purpose = models.CharField(max_length=20, choices=PURPOSE_CHOICES)
    challenge = models.CharField(max_length=255)

    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField()

    class Meta:
        db_table = "usuarios_passkey_challenge"
        verbose_name = "Challenge de Passkey"
        verbose_name_plural = "Challenges de Passkey"
        indexes = [models.Index(fields=["user", "purpose"])]

    def is_expired(self) -> bool:
        return timezone.now() >= self.expires_at

    def __str__(self) -> str:  # pragma: no cover
        return f"{self.purpose} - user {self.user_id}"
