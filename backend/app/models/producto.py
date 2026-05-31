"""Modelo Producto. Tecnología: Flask-SQLAlchemy (tabla productos + relación con Categoria)."""
from ..extensions import db


class Producto(db.Model):
    """
    Producto del catálogo (CPU, GPU, periférico, etc.).
    Numeric(12, 2) para el precio porque float introduce errores de redondeo con plata.
    """

    __tablename__ = "productos"

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(200), nullable=False)
    descripcion = db.Column(db.String(1000))
    precio = db.Column(db.Numeric(12, 2), nullable=False)
    stock = db.Column(db.Integer, nullable=False)
    imagen_url = db.Column(db.String(500))
    marca = db.Column(db.String(80))

    # Relación muchos-a-uno: cada producto pertenece a una categoría.
    categoria_id = db.Column(db.Integer, db.ForeignKey("categorias.id"))
    categoria = db.relationship("Categoria", lazy="joined")

    def to_dict(self):
        # imagenUrl en camelCase para no romper el frontend React (que lee producto.imagenUrl).
        return {
            "id": self.id,
            "nombre": self.nombre,
            "descripcion": self.descripcion,
            "precio": float(self.precio),
            "stock": self.stock,
            "imagenUrl": self.imagen_url,
            "marca": self.marca,
            "categoria": self.categoria.to_dict() if self.categoria else None,
        }
