"""
Punto de entrada del backend.

Tecnologías: psycopg2 (crea la base PostgreSQL si no existe) + servidor de desarrollo
de Flask (Werkzeug).

Arrancar con:
    python run.py

Antes de crear la app intenta crear la base de datos PostgreSQL si no existe
(equivalente al createDatabaseIfNotExist=true de la URL JDBC del backend Java).
Si el usuario no tiene permiso para crear bases, hay que crearla a mano
(ver INSTRUCCIONES.md) — el arranque continúa igual.
"""
import psycopg2
from psycopg2 import sql

from app import create_app
from app.config import Config


def ensure_database():
    """Crea la base de datos de la app si todavía no existe."""
    try:
        # Nos conectamos a la base de mantenimiento "postgres" para poder crear la nuestra.
        conn = psycopg2.connect(
            dbname="postgres",
            user=Config.DB_USER,
            password=Config.DB_PASSWORD,
            host=Config.DB_HOST,
            port=Config.DB_PORT,
        )
        conn.autocommit = True
        with conn.cursor() as cur:
            cur.execute("SELECT 1 FROM pg_database WHERE datname = %s", (Config.DB_NAME,))
            if cur.fetchone() is None:
                cur.execute(
                    sql.SQL("CREATE DATABASE {}").format(sql.Identifier(Config.DB_NAME))
                )
                print(f"[db] Base de datos '{Config.DB_NAME}' creada.")
        conn.close()
    except Exception as exc:  # noqa: BLE001
        print(f"[db] No se pudo verificar/crear la base automáticamente: {exc}")
        print("[db] Creala manualmente si hace falta (ver INSTRUCCIONES.md).")


ensure_database()
app = create_app()


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=Config.PORT, debug=True)
