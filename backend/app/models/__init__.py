"""
Reexporta los modelos para poder importarlos cómodamente:
    from app.models import Usuario, Producto, Categoria, Orden, OrdenItem

Tecnologías: Flask-SQLAlchemy (todos los modelos heredan de db.Model).
"""
from .categoria import Categoria
from .producto import Producto
from .usuario import Usuario
from .orden import Orden
from .orden_item import OrdenItem

__all__ = ["Categoria", "Producto", "Usuario", "Orden", "OrdenItem"]
