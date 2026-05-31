"""
Extensiones de Flask instanciadas sin app (patrón factory).
Se inicializan dentro de create_app() con db.init_app(app), etc.
Esto evita imports circulares: los modelos importan `db` desde acá.

Tecnologías: Flask-SQLAlchemy (ORM), Flask-Bcrypt (hashing de contraseñas),
Flask-JWT-Extended (JWT) y Flask-Cors (CORS).
"""
from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt
from flask_jwt_extended import JWTManager
from flask_cors import CORS

db = SQLAlchemy()       # ORM (equivalente a JPA/Hibernate)
bcrypt = Bcrypt()       # hashing de contraseñas
jwt = JWTManager()      # generación/validación de JWT
cors = CORS()           # CORS para el frontend
