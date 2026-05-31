"""
Configuración central de la app (equivalente a application.properties del backend Java).
Lee valores desde variables de entorno (.env) con defaults razonables para desarrollo.

Tecnologías: python-dotenv (carga el archivo .env a variables de entorno).
"""
import os
from datetime import timedelta

from dotenv import load_dotenv

# Carga el archivo .env (si existe) a las variables de entorno
load_dotenv()


class Config:
    # --- PostgreSQL ---
    DB_USER = os.getenv("DB_USER", "culturagamer")
    DB_PASSWORD = os.getenv("DB_PASSWORD", "culturagamer")
    DB_HOST = os.getenv("DB_HOST", "localhost")
    DB_PORT = os.getenv("DB_PORT", "5432")
    DB_NAME = os.getenv("DB_NAME", "culturagamer")

    # Si está definida DATABASE_URL se usa tal cual; sino se arma con las partes de arriba.
    SQLALCHEMY_DATABASE_URI = os.getenv(
        "DATABASE_URL",
        f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}",
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # --- Servidor ---
    PORT = int(os.getenv("PORT", "8080"))

    # --- JWT ---
    JWT_SECRET_KEY = os.getenv(
        "JWT_SECRET",
        "cultura-gamer-secret-key-para-firmar-tokens-jwt-tp-universidad-2026",
    )
    # Tiempo de vida del token (los .properties Java lo definían en milisegundos)
    JWT_ACCESS_TOKEN_EXPIRES = timedelta(
        milliseconds=int(os.getenv("JWT_EXPIRATION_MS", "86400000"))
    )
