"""Modelo Categoria. Tecnología: Flask-SQLAlchemy (mapeo ORM a la tabla categorias)."""
from ..extensions import db


class Categoria(db.Model):
    """Categoría de productos (ej: "Procesadores", "Placas de video")."""

    __tablename__ = "categorias"

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(80), nullable=False, unique=True)
    descripcion = db.Column(db.String(255))

    def to_dict(self):
        return {
            "id": self.id,
            "nombre": self.nombre,
            "descripcion": self.descripcion,
        }
