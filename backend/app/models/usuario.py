"""Modelo Usuario. Tecnología: Flask-SQLAlchemy (tabla usuarios); la password se guarda hasheada con BCrypt."""
from ..extensions import db


class Usuario(db.Model):
    """
    Usuario registrado en el sistema.
    La contraseña se guarda hasheada con BCrypt (nunca en texto plano).
    """

    __tablename__ = "usuarios"

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), nullable=False, unique=True)
    email = db.Column(db.String(150), nullable=False, unique=True)
    # Hash BCrypt — nunca exponer al frontend
    password = db.Column(db.String(255), nullable=False)
    nombre = db.Column(db.String(100))
    rol = db.Column(db.String(20), nullable=False, default="USER")

    def to_dict(self):
        # Ojo: no incluye el password a propósito.
        return {
            "id": self.id,
            "username": self.username,
            "email": self.email,
            "nombre": self.nombre,
            "rol": self.rol,
        }
