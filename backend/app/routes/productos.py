"""
Endpoints del catálogo (públicos — cualquiera puede navegar productos sin login).
Equivalente al ProductoController + ProductoService del backend Java.

Tecnologías: Flask (Blueprint) + Flask-SQLAlchemy (queries con filtros dinámicos).
"""
from flask import Blueprint, request

from ..extensions import db
from ..models import Producto
from ..errors import ApiError

productos_bp = Blueprint("productos", __name__)


@productos_bp.get("/api/productos")
def listar():
    """
    GET /api/productos
    GET /api/productos?texto=ryzen&categoriaId=1&precioMin=100000&precioMax=500000
    Todos los parámetros son opcionales; si vienen null/vacíos no se filtra por ese criterio.
    """
    texto = request.args.get("texto", type=str)
    categoria_id = request.args.get("categoriaId", type=int)
    precio_min = request.args.get("precioMin", type=float)
    precio_max = request.args.get("precioMax", type=float)

    query = Producto.query
    if texto and texto.strip():
        # LOWER + LIKE → búsqueda case-insensitive en nombre o descripción.
        patron = f"%{texto.strip().lower()}%"
        query = query.filter(
            db.or_(
                db.func.lower(Producto.nombre).like(patron),
                db.func.lower(Producto.descripcion).like(patron),
            )
        )
    if categoria_id is not None:
        query = query.filter(Producto.categoria_id == categoria_id)
    if precio_min is not None:
        query = query.filter(Producto.precio >= precio_min)
    if precio_max is not None:
        query = query.filter(Producto.precio <= precio_max)

    productos = query.order_by(Producto.id).all()
    return [p.to_dict() for p in productos]


@productos_bp.get("/api/productos/<int:producto_id>")
def obtener(producto_id):
    producto = db.session.get(Producto, producto_id)
    if not producto:
        raise ApiError(f"Producto no encontrado: {producto_id}")
    return producto.to_dict()
