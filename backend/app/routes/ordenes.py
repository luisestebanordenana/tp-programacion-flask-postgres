"""
Endpoints de órdenes (requieren autenticación con JWT).
Equivalente al OrdenController + OrdenService del backend Java.
@jwt_required() valida el header "Authorization: Bearer <token>" automáticamente.

Tecnologías: Flask (Blueprint) + Flask-JWT-Extended (jwt_required, get_jwt_identity)
+ Flask-SQLAlchemy (transacción del checkout con descuento de stock).
"""
from decimal import Decimal

from flask import Blueprint, request
from flask_jwt_extended import jwt_required, get_jwt_identity

from ..extensions import db
from ..models import Usuario, Producto, Orden, OrdenItem
from ..errors import ApiError

ordenes_bp = Blueprint("ordenes", __name__)


def _usuario_actual():
    """Recupera el Usuario a partir del username guardado en el JWT (el 'subject')."""
    username = get_jwt_identity()
    usuario = Usuario.query.filter_by(username=username).first()
    if not usuario:
        raise ApiError("Usuario no encontrado")
    return usuario


@ordenes_bp.post("/api/ordenes/checkout")
@jwt_required()
def checkout():
    """
    Crea una orden a partir del carrito recibido.
    Es transaccional: si algo falla (ej. stock insuficiente) se hace rollback
    y no queda una orden a medias ni stock descontado de más.
    Valida stock y descuenta del inventario.
    """
    usuario = _usuario_actual()

    data = request.get_json(silent=True) or {}
    items = data.get("items")
    if not items:
        raise ApiError("El carrito está vacío")

    orden = Orden(usuario=usuario, total=Decimal("0"))
    total = Decimal("0")

    for item in items:
        producto = db.session.get(Producto, item.get("productoId"))
        if not producto:
            raise ApiError(f"Producto no encontrado: {item.get('productoId')}")

        cantidad = int(item.get("cantidad") or 0)
        if cantidad < 1:
            raise ApiError(f"Cantidad inválida para: {producto.nombre}")
        if producto.stock < cantidad:
            raise ApiError(f"Stock insuficiente para: {producto.nombre}")

        # Descuento de stock
        producto.stock -= cantidad

        orden.items.append(
            OrdenItem(
                producto=producto,
                cantidad=cantidad,
                # Guardamos el precio histórico (el del producto puede cambiar después).
                precio_unitario=producto.precio,
            )
        )

        # Sumamos al total: precio * cantidad
        total += producto.precio * cantidad

    orden.total = total
    db.session.add(orden)
    db.session.commit()
    return orden.to_dict()


@ordenes_bp.get("/api/ordenes/mis-ordenes")
@jwt_required()
def mis_ordenes():
    usuario = _usuario_actual()
    ordenes = (
        Orden.query.filter_by(usuario_id=usuario.id)
        .order_by(Orden.fecha.desc())
        .all()
    )
    return [o.to_dict() for o in ordenes]
