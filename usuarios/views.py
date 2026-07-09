"""
Vistas tradicionales de Django para usuarios (templates HTML) - app EMIL
autoinstalable. Debe mantenerse equivalente a
cocogum_colombia/usuarios/views.py (misma UX de registro/login/biometria).
"""
import base64
import json
from datetime import timedelta
from decimal import Decimal

from django.conf import settings
from django.http import JsonResponse
from django.shortcuts import render, redirect
from django.contrib import messages
from django.utils import timezone
from django.views.decorators.http import require_http_methods
from django.db.models import Q

from usuarios.models import Usuario, TipoUsuario, UsuarioPasskey, UsuarioPasskeyChallenge
from usuarios.schema_guard import SchemaInconsistencyError
from emil import vavir_client


def _b64url_to_bytes(value: str) -> bytes:
    padded = value + "=" * (-len(value) % 4)
    return base64.urlsafe_b64decode(padded.encode("utf-8"))


def _bytes_to_b64url(value: bytes) -> str:
    return base64.urlsafe_b64encode(value).rstrip(b"=").decode("utf-8")


def _load_webauthn():
    from webauthn import (
        generate_registration_options,
        verify_registration_response,
        generate_authentication_options,
        verify_authentication_response,
    )
    from webauthn.helpers.structs import (
        AttestationConveyancePreference,
        AuthenticationCredential,
        AuthenticatorSelectionCriteria,
        PublicKeyCredentialDescriptor,
        PublicKeyCredentialType,
        RegistrationCredential,
        UserVerificationRequirement,
    )
    return {
        "generate_registration_options": generate_registration_options,
        "verify_registration_response": verify_registration_response,
        "generate_authentication_options": generate_authentication_options,
        "verify_authentication_response": verify_authentication_response,
        "AttestationConveyancePreference": AttestationConveyancePreference,
        "AuthenticationCredential": AuthenticationCredential,
        "AuthenticatorSelectionCriteria": AuthenticatorSelectionCriteria,
        "PublicKeyCredentialDescriptor": PublicKeyCredentialDescriptor,
        "PublicKeyCredentialType": PublicKeyCredentialType,
        "RegistrationCredential": RegistrationCredential,
        "UserVerificationRequirement": UserVerificationRequirement,
    }


def _get_session_usuario(request):
    usuario_id = request.session.get("usuario_id")
    if not usuario_id:
        return None
    try:
        return Usuario.objects.get(id=usuario_id)
    except Usuario.DoesNotExist:
        return None


def _store_challenge(user_id, purpose, challenge_b64):
    timeout = timedelta(seconds=settings.PASSKEYS_CHALLENGE_TIMEOUT_SECONDS)
    UsuarioPasskeyChallenge.objects.filter(user_id=user_id, purpose=purpose).delete()
    return UsuarioPasskeyChallenge.objects.create(
        user_id=user_id,
        purpose=purpose,
        challenge=challenge_b64,
        expires_at=timezone.now() + timeout,
    )


def _get_valid_challenge(user_id, purpose):
    challenge = (
        UsuarioPasskeyChallenge.objects.filter(user_id=user_id, purpose=purpose)
        .order_by("-created_at")
        .first()
    )
    if not challenge:
        return None
    if challenge.is_expired():
        challenge.delete()
        return None
    return challenge


@require_http_methods(["GET", "POST"])
def registro_view(request):
    """Vista de registro de usuarios (template HTML)."""

    if request.method == "POST":
        try:
            password = request.POST.get("password")
            password_confirm = request.POST.get("password_confirm")
            if password != password_confirm:
                messages.error(request, "Las contraseñas no coinciden")
                return render(request, "registro.html")

            username = request.POST.get("username")
            if Usuario.objects.filter(username=username).exists():
                messages.error(request, "El nombre de usuario ya está en uso")
                return render(request, "registro.html")

            celular = request.POST.get("celular")
            if Usuario.objects.filter(celular=celular).exists():
                messages.error(request, "El número de celular ya está registrado")
                return render(request, "registro.html")

            lat_raw = (request.POST.get("coordenadas_lat") or "").strip()
            lon_raw = (request.POST.get("coordenadas_lon") or "").strip()
            try:
                lat = Decimal(lat_raw) if lat_raw else None
            except Exception:
                lat = None
            try:
                lon = Decimal(lon_raw) if lon_raw else None
            except Exception:
                lon = None

            usuario = Usuario(
                username=username,
                email=request.POST.get("email", ""),
                celular=celular,
                codigo_departamento=request.POST.get("codigo_departamento"),
                codigo_municipio=request.POST.get("codigo_municipio"),
                coordenadas_lat=lat,
                coordenadas_lon=lon,
                tipo_usuario=TipoUsuario.INVITADO,
                nombres=request.POST.get("nombres", ""),
                primer_apellido=request.POST.get("primer_apellido", ""),
                segundo_apellido=request.POST.get("segundo_apellido", ""),
            )
            usuario.set_password(password)
            usuario.save()

            messages.success(request, "Cuenta creada exitosamente. Ya puedes iniciar sesión.")
            return redirect("usuarios_web:login")

        except Exception as e:
            messages.error(request, f"Error al crear la cuenta: {str(e)}")
            return render(request, "registro.html")

    return render(request, "registro.html", {
        "google_maps_api_key": getattr(settings, "GOOGLE_MAPS_API_KEY", ""),
    })


@require_http_methods(["GET", "POST"])
def login_view(request):
    """Vista de login (template HTML)."""

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        from usuarios.backends import MultiLoginBackend
        backend = MultiLoginBackend()
        try:
            usuario = backend.authenticate(request, username=username, password=password)
        except SchemaInconsistencyError:
            messages.error(
                request,
                "El sistema está en mantenimiento de base de datos. "
                "Por favor contacte al administrador de su EMIL.",
            )
            return render(request, "login.html")

        if usuario:
            request.session["usuario_id"] = usuario.id
            request.session["usuario_username"] = usuario.username
            request.session["usuario_tipo"] = usuario.tipo_usuario
            messages.success(request, f"Bienvenido {usuario.get_full_name() or usuario.username}")
            return redirect("usuarios_web:dashboard_accion")
        else:
            messages.error(request, "Usuario o contraseña incorrectos")

    return render(request, "login.html")


@require_http_methods(["GET"])
def logout_view(request):
    request.session.flush()
    messages.success(request, "Sesión cerrada exitosamente")
    return redirect("usuarios_web:login")


@require_http_methods(["GET"])
def dashboard_accion_view(request):
    usuario_id = request.session.get("usuario_id")
    if not usuario_id:
        messages.warning(request, "Debes iniciar sesión para acceder al dashboard")
        return redirect("usuarios_web:login")

    try:
        usuario = Usuario.objects.get(id=usuario_id)
        return render(request, "dashboard_accion.html", {"usuario": usuario})
    except Usuario.DoesNotExist:
        messages.error(request, "Usuario no encontrado")
        request.session.flush()
        return redirect("usuarios_web:login")


@require_http_methods(["GET"])
def perfil_view(request):
    usuario_id = request.session.get("usuario_id")
    if not usuario_id:
        messages.warning(request, "Debes iniciar sesión para ver tu perfil")
        return redirect("usuarios_web:login")

    try:
        usuario = Usuario.objects.get(id=usuario_id)
        passkeys = UsuarioPasskey.objects.filter(user_id=usuario.id, is_active=True).order_by("-created_at")
        return render(request, "perfil.html", {"usuario": usuario, "passkeys": passkeys})
    except Usuario.DoesNotExist:
        messages.error(request, "Usuario no encontrado")
        request.session.flush()
        return redirect("usuarios_web:login")


@require_http_methods(["GET"])
def vavir_dashboard_view(request):
    """Dashboard simple de VAVIR (HTML), consultando el saldo real via
    vavir_client.consultar_wallet (no hay modelo Transaccion local: la
    fuente de verdad es el microservicio VAVIR)."""

    usuario_id = request.session.get("usuario_id")
    if not usuario_id:
        messages.warning(request, "Debes iniciar sesión para ver VAVIR")
        return redirect("usuarios_web:login")

    try:
        usuario = Usuario.objects.get(id=usuario_id)
    except Usuario.DoesNotExist:
        messages.error(request, "Usuario no encontrado")
        request.session.flush()
        return redirect("usuarios_web:login")

    afiliado_id = (usuario.cep or "").strip() or (usuario.codigo_efam or "").strip() or usuario.username

    if not usuario.puede_usar_vavir:
        return render(request, "vavir/vavir_dashboard.html", {
            "usuario": usuario,
            "afiliado_id": afiliado_id,
            "puede_usar_vavir": False,
        })

    balance_vavir = Decimal("0")
    transacciones = []
    try:
        wallet = vavir_client.consultar_wallet(afiliado_id)
        balance_vavir = wallet.get("balance", 0)
        transacciones = wallet.get("transacciones", [])
    except vavir_client.VavirClientError as exc:
        messages.warning(request, f"No se pudo consultar VAVIR en este momento: {exc}")

    return render(request, "vavir/vavir_dashboard.html", {
        "usuario": usuario,
        "afiliado_id": afiliado_id,
        "puede_usar_vavir": True,
        "balance_vavir": balance_vavir,
        "transacciones": transacciones,
    })


@require_http_methods(["POST"])
def passkey_register_options(request):
    webauthn = _load_webauthn()

    usuario = _get_session_usuario(request)
    if not usuario:
        return JsonResponse({"error": "Debe iniciar sesión."}, status=403)

    existing = UsuarioPasskey.objects.filter(user_id=usuario.id, is_active=True).order_by("-created_at")
    exclude_credentials = [
        webauthn["PublicKeyCredentialDescriptor"](
            id=_b64url_to_bytes(passkey.credential_id),
            type=webauthn["PublicKeyCredentialType"].PUBLIC_KEY,
        )
        for passkey in existing
    ]

    options = webauthn["generate_registration_options"](
        rp_id=settings.PASSKEYS_RP_ID,
        rp_name=settings.PASSKEYS_RP_NAME,
        user_id=str(usuario.id).encode("utf-8"),
        user_name=usuario.username,
        user_display_name=usuario.get_full_name() or usuario.username,
        attestation=webauthn["AttestationConveyancePreference"].NONE,
        authenticator_selection=webauthn["AuthenticatorSelectionCriteria"](
            user_verification=webauthn["UserVerificationRequirement"].PREFERRED,
        ),
        exclude_credentials=exclude_credentials,
    )

    challenge_b64 = _bytes_to_b64url(options.challenge)
    _store_challenge(usuario.id, UsuarioPasskeyChallenge.PURPOSE_REGISTRATION, challenge_b64)

    return JsonResponse(json.loads(options.json()))


@require_http_methods(["POST"])
def passkey_register_verify(request):
    webauthn = _load_webauthn()

    usuario = _get_session_usuario(request)
    if not usuario:
        return JsonResponse({"error": "Debe iniciar sesión."}, status=403)

    challenge = _get_valid_challenge(usuario.id, UsuarioPasskeyChallenge.PURPOSE_REGISTRATION)
    if not challenge:
        return JsonResponse({"error": "Challenge expirado o inválido."}, status=400)

    credential = webauthn["RegistrationCredential"].parse_raw(request.body)
    verification = webauthn["verify_registration_response"](
        credential=credential,
        expected_challenge=_b64url_to_bytes(challenge.challenge),
        expected_origin=settings.PASSKEYS_ORIGIN,
        expected_rp_id=settings.PASSKEYS_RP_ID,
        require_user_verification=True,
    )

    payload = json.loads(request.body)
    transports = payload.get("response", {}).get("transports") if isinstance(payload, dict) else None

    user_handle = getattr(verification, "user_handle", None)
    UsuarioPasskey.objects.create(
        user_id=usuario.id,
        username=usuario.username,
        credential_id=_bytes_to_b64url(verification.credential_id),
        public_key=_bytes_to_b64url(verification.credential_public_key),
        sign_count=verification.sign_count,
        transports=transports or [],
        user_handle=_bytes_to_b64url(user_handle or b""),
    )

    challenge.delete()
    return JsonResponse({"status": "ok"})


@require_http_methods(["POST"])
def passkey_auth_options(request):
    webauthn = _load_webauthn()

    try:
        payload = json.loads(request.body)
    except json.JSONDecodeError:
        payload = {}

    identifier = (payload.get("identifier") or "").strip()
    if not identifier:
        return JsonResponse({"error": "Debe indicar usuario/email/celular."}, status=400)

    usuario = (
        Usuario.objects.filter(Q(username=identifier) | Q(email=identifier) | Q(celular=identifier)).first()
    )
    if not usuario:
        return JsonResponse({"error": "Usuario no encontrado."}, status=404)

    passkeys = UsuarioPasskey.objects.filter(user_id=usuario.id, is_active=True).order_by("-created_at")
    if not passkeys.exists():
        return JsonResponse({"error": "No hay biometría registrada para este usuario."}, status=404)

    allow_credentials = [
        webauthn["PublicKeyCredentialDescriptor"](
            id=_b64url_to_bytes(passkey.credential_id),
            type=webauthn["PublicKeyCredentialType"].PUBLIC_KEY,
        )
        for passkey in passkeys
    ]

    options = webauthn["generate_authentication_options"](
        rp_id=settings.PASSKEYS_RP_ID,
        allow_credentials=allow_credentials,
        user_verification=webauthn["UserVerificationRequirement"].PREFERRED,
    )

    challenge_b64 = _bytes_to_b64url(options.challenge)
    _store_challenge(usuario.id, UsuarioPasskeyChallenge.PURPOSE_AUTHENTICATION, challenge_b64)

    return JsonResponse(json.loads(options.json()))


@require_http_methods(["POST"])
def passkey_auth_verify(request):
    webauthn = _load_webauthn()

    payload = json.loads(request.body)
    credential_id = payload.get("id") or payload.get("rawId")
    if not credential_id:
        return JsonResponse({"error": "Credencial inválida."}, status=400)

    try:
        passkey = UsuarioPasskey.objects.get(credential_id=credential_id, is_active=True)
    except UsuarioPasskey.DoesNotExist:
        return JsonResponse({"error": "Passkey no encontrada."}, status=404)

    challenge = _get_valid_challenge(passkey.user_id, UsuarioPasskeyChallenge.PURPOSE_AUTHENTICATION)
    if not challenge:
        return JsonResponse({"error": "Challenge expirado o inválido."}, status=400)

    credential = webauthn["AuthenticationCredential"].parse_raw(request.body)
    verification = webauthn["verify_authentication_response"](
        credential=credential,
        expected_challenge=_b64url_to_bytes(challenge.challenge),
        expected_origin=settings.PASSKEYS_ORIGIN,
        expected_rp_id=settings.PASSKEYS_RP_ID,
        credential_public_key=_b64url_to_bytes(passkey.public_key),
        credential_current_sign_count=passkey.sign_count,
        require_user_verification=True,
    )

    new_sign_count = getattr(verification, "new_sign_count", None)
    if new_sign_count is None:
        new_sign_count = getattr(verification, "sign_count", passkey.sign_count)
    passkey.sign_count = new_sign_count
    passkey.last_used_at = timezone.now()
    passkey.save(update_fields=["sign_count", "last_used_at"])

    usuario = Usuario.objects.get(id=passkey.user_id)
    usuario.last_login = timezone.now()
    usuario.save(update_fields=["last_login"])

    request.session["usuario_id"] = usuario.id
    request.session["usuario_username"] = usuario.username
    request.session["usuario_tipo"] = usuario.tipo_usuario

    challenge.delete()
    return JsonResponse({"status": "ok"})
