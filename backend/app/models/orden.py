"""Modelo Orden. Tecnología: Flask-SQLAlchemy (tabla ordenes + relación uno-a-muchos con OrdenItem)."""
from datetime import datetime

from ..extensions import db


class Orden(db.Model):
    """
    Orden de compra (checkout simulado).
    Tiene un usuario, una lista de items y un total calculado.
    """

    __tablename__ = "ordenes"

    id = db.Column(db.Integer, primary_key=True)
    usuario_id = db.Column(db.Integer, db.ForeignKey("usuarios.id"), nullable=False)
    usuario = db.relationship("Usuario", lazy="joined")
    fecha = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    total = db.Column(db.Numeric(12, 2), nullable=False)
    estado = db.Column(db.String(30), nullable=False, default="CONFIRMADA")

    # cascade all + delete-orphan: al guardar la orden se guardan los items;
    # al borrar la orden se borran sus items.
    items = db.relationship(
        "OrdenItem",
        back_populates="orden",
        cascade="all, delete-orphan",
        lazy="joined",
    )

    def to_dict(self):
        return {
            "id": self.id,
            "fecha": self.fecha.isoformat(),
            "total": float(self.total),
            "estado": self.estado,
            "items": [item.to_dict() for item in self.items],
        }
