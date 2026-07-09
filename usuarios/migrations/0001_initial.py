from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Usuario",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("username", models.CharField(max_length=150, unique=True)),
                ("email", models.EmailField(blank=True, default="", max_length=254)),
                ("celular", models.CharField(max_length=30, unique=True)),
                ("password", models.CharField(blank=True, default="", max_length=128)),
                ("nombres", models.CharField(blank=True, default="", max_length=160)),
                ("primer_apellido", models.CharField(blank=True, default="", max_length=120)),
                ("segundo_apellido", models.CharField(blank=True, default="", max_length=120)),
                ("codigo_departamento", models.CharField(blank=True, default="", max_length=20)),
                ("codigo_municipio", models.CharField(blank=True, default="", max_length=20)),
                ("coordenadas_lat", models.DecimalField(blank=True, decimal_places=6, max_digits=10, null=True)),
                ("coordenadas_lon", models.DecimalField(blank=True, decimal_places=6, max_digits=10, null=True)),
                ("tipo_usuario", models.CharField(choices=[("invitado", "Invitado"), ("afiliado", "Afiliado"), ("asociado", "Asociado"), ("socio_emprodem", "Socio EMPRODEM")], db_index=True, default="invitado", max_length=20)),
                ("codigo_efam", models.CharField(blank=True, db_index=True, default="", max_length=16)),
                ("cep", models.CharField(blank=True, db_index=True, default="", max_length=10)),
                ("puede_usar_vavir", models.BooleanField(default=False)),
                ("is_active", models.BooleanField(default=True)),
                ("last_login", models.DateTimeField(blank=True, null=True)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
            ],
            options={
                "verbose_name": "Usuario",
                "verbose_name_plural": "Usuarios",
                "db_table": "usuarios_usuario",
            },
        ),
        migrations.CreateModel(
            name="UsuarioPasskey",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("username", models.CharField(blank=True, default="", max_length=150)),
                ("credential_id", models.CharField(max_length=255, unique=True)),
                ("public_key", models.TextField()),
                ("sign_count", models.BigIntegerField(default=0)),
                ("transports", models.JSONField(blank=True, default=list)),
                ("user_handle", models.CharField(blank=True, default="", max_length=255)),
                ("device_name", models.CharField(blank=True, default="", max_length=120)),
                ("is_active", models.BooleanField(default=True)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("last_used_at", models.DateTimeField(blank=True, null=True)),
                ("user", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="passkeys", to="usuarios.usuario")),
            ],
            options={
                "verbose_name": "Passkey (WebAuthn)",
                "verbose_name_plural": "Passkeys (WebAuthn)",
                "db_table": "usuarios_passkey",
            },
        ),
        migrations.CreateModel(
            name="UsuarioPasskeyChallenge",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("purpose", models.CharField(choices=[("registration", "Registro"), ("authentication", "Autenticación")], max_length=20)),
                ("challenge", models.CharField(max_length=255)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("expires_at", models.DateTimeField()),
                ("user", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="passkey_challenges", to="usuarios.usuario")),
            ],
            options={
                "verbose_name": "Challenge de Passkey",
                "verbose_name_plural": "Challenges de Passkey",
                "db_table": "usuarios_passkey_challenge",
            },
        ),
        migrations.AddIndex(
            model_name="usuariopasskey",
            index=models.Index(fields=["user", "is_active"], name="usuarios_pa_user_id_9f3a11_idx"),
        ),
        migrations.AddIndex(
            model_name="usuariopasskeychallenge",
            index=models.Index(fields=["user", "purpose"], name="usuarios_pc_user_id_7b2c44_idx"),
        ),
    ]
