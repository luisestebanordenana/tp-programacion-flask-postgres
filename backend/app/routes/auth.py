"""
Endpoints de autenticación (públicos, no requieren token).
Equivalente al AuthController + AuthService del backend Java.

Tecnologías: Flask (Blueprint) + Flask-JWT-Extended (create_access_token) + Flask-Bcrypt (hash de contraseñas).
"""
from flask import Blueprint, request
from flask_jwt_extended import create_access_token

from ..extensions import db, bcrypt
from ..models import Usuario
from ..errors import ApiError

auth_bp = Blueprint("auth", __name__)


def _auth_response(token, usuario):
    """Respuesta del login/register: token JWT + datos básicos del usuario."""
    return {
        "token": token,
        "username": usuario.username,
        "email": usuario.email,
        "nombre": usuario.nombre,
        "rol": usuario.rol,
    }


@auth_bp.post("/api/auth/register")
def register():
    data = request.get_json(silent=True) or {}
    username = (data.get("username") or "").strip()
    email = (data.get("email") or "").strip()
    password = data.get("password") or ""
    nombre = data.get("nombre")

    # Validaciones equivalentes a las anotaciones @Valid de los DTOs Java.
    if not (3 <= len(username) <= 80):
        raise ApiError("El nombre de usuario debe tener entre 3 y 80 caracteres")
    if "@" not in email or "." not in email:
        raise ApiError("El email no es válido")
    if not (6 <= len(password) <= 100):
        raise ApiError("La contraseña debe tener entre 6 y 100 caracteres")

    if Usuario.query.filter_by(username=username).first():
        raise ApiError("El nombre de usuario ya está en uso")
    if Usuario.query.filter_by(email=email).first():
        raise ApiError("El email ya está registrado")

    usuario = Usuario(
        username=username,
        email=email,
        nombre=nombre,
        # ¡Nunca guardar la contraseña en texto plano!
        password=bcrypt.generate_password_hash(password).decode("utf-8"),
        rol="USER",
    )
    db.session.add(usuario)
    db.session.commit()

    token = create_access_token(identity=usuario.username)
    return _auth_response(token, usuario)


@auth_bp.post("/api/auth/login")
def login():
    data = request.get_json(silent=True) or {}
    username = data.get("username") or ""
    password = data.get("password") or ""

    usuario = Usuario.query.filter_by(username=username).first()
    # check_password_hash compara el hash guardado con la contraseña recibida.
    if not usuario or not bcrypt.check_password_hash(usuario.password, password):
        raise ApiError("Usuario o contraseña incorrectos", status_code=401)

    token = create_access_token(identity=usuario.username)
    return _auth_response(token, usuario)
