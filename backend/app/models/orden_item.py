"""Modelo OrdenItem. Tecnología: Flask-SQLAlchemy (tabla orden_items, línea individual de una orden)."""
from ..extensions import db


class OrdenItem(db.Model):
    """
    Línea individual dentro de una orden (un producto + cantidad + precio histórico).
    Guardamos precio_unitario al momento de compra porque el precio del producto puede cambiar después.
    """

    __tablename__ = "orden_items"

    id = db.Column(db.Integer, primary_key=True)
    orden_id = db.Column(db.Integer, db.ForeignKey("ordenes.id"), nullable=False)
    orden = db.relationship("Orden", back_populates="items")

    producto_id = db.Column(db.Integer, db.ForeignKey("productos.id"), nullable=False)
    producto = db.relationship("Producto", lazy="joined")

    cantidad = db.Column(db.Integer, nullable=False)
    precio_unitario = db.Column(db.Numeric(12, 2), nullable=False)

    def to_dict(self):
        # precioUnitario en camelCase para el frontend React.
        return {
            "id": self.id,
            "producto": self.producto.to_dict() if self.producto else None,
            "cantidad": self.cantidad,
            "precioUnitario": float(self.precio_unitario),
        }
