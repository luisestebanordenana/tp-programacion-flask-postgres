"""
Fábrica de la aplicación Flask (patrón "application factory").
Equivalente a la clase CulturaGamerApplication + SecurityConfig del backend Java.

Tecnologías: Flask (creación de la app, registro de blueprints e inicialización de las extensiones).
"""
from flask import Flask

from .config import Config
from .extensions import db, bcrypt, jwt, cors
from .errors import register_error_handlers


def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)
    # Aceptamos rutas con o sin barra final (/api/productos y /api/productos/).
    app.url_map.strict_slashes = False

    # Inicializamos las extensiones con la app.
    db.init_app(app)
    bcrypt.init_app(app)
    jwt.init_app(app)
    # CORS: permite que el frontend (Vite en 5173) llame al backend.
    cors.init_app(
        app,
        resources={r"/api/*": {"origins": ["http://localhost:5173", "http://localhost:3000"]}},
        supports_credentials=True,
    )

    register_error_handlers(app)

    # Registramos los blueprints (cada uno agrupa endpoints relacionados).
    from .routes.auth import auth_bp
    from .routes.productos import productos_bp
    from .routes.categorias import categorias_bp
    from .routes.ordenes import ordenes_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(productos_bp)
    app.register_blueprint(categorias_bp)
    app.register_blueprint(ordenes_bp)

    # Importamos los modelos para que SQLAlchemy los conozca, creamos las tablas
    # y cargamos los datos de muestra si la base está vacía.
    with app.app_context():
        from . import models  # noqa: F401  (registra los modelos en el metadata)
        from .seed import seed_data

        db.create_all()
        seed_data()

    return app
