"""
Endpoint de categorías (público).
Equivalente al CategoriaController + CategoriaService del backend Java.

Tecnologías: Flask (Blueprint) + Flask-SQLAlchemy.
"""
from flask import Blueprint

from ..models import Categoria

categorias_bp = Blueprint("categorias", __name__)


@categorias_bp.get("/api/categorias")
def listar():
    categorias = Categoria.query.order_by(Categoria.id).all()
    return [c.to_dict() for c in categorias]
