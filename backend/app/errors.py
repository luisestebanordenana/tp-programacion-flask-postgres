"""
Manejo centralizado de errores (equivalente al GlobalExceptionHandler de Spring).
Todas las respuestas de error tienen el formato { "error": "mensaje" } que el frontend espera.

Tecnologías: Flask (app.errorhandler) + Flask-JWT-Extended (callbacks de errores de token).
"""
from .extensions import db, jwt


class ApiError(Exception):
    """
    Excepción de negocio. Se lanza desde las rutas/servicios con un mensaje claro
    y un status HTTP (400 por defecto, 401 para credenciales/sesión inválida).
    """

    def __init__(self, message, status_code=400):
        super().__init__(message)
        self.message = message
        self.status_code = status_code


def register_error_handlers(app):
    @app.errorhandler(ApiError)
    def handle_api_error(err):
        # Si hubo cambios pendientes en la sesión (ej. descuento de stock a mitad
        # de un checkout que falló), los descartamos para no dejar datos a medias.
        db.session.rollback()
        return {"error": err.message}, err.status_code

    @app.errorhandler(404)
    def handle_not_found(_err):
        return {"error": "Recurso no encontrado"}, 404

    @app.errorhandler(405)
    def handle_method_not_allowed(_err):
        return {"error": "Método no permitido"}, 405

    @app.errorhandler(Exception)
    def handle_unexpected(err):
        # Cualquier error no contemplado: rollback y 500 genérico (sin filtrar el stack trace).
        db.session.rollback()
        app.logger.exception("Error inesperado: %s", err)
        return {"error": "Error interno del servidor"}, 500

    # --- Respuestas JSON consistentes para los errores de JWT ---
    @jwt.unauthorized_loader
    def missing_token(_reason):
        return {"error": "Falta el token de autenticación"}, 401

    @jwt.invalid_token_loader
    def invalid_token(_reason):
        return {"error": "Token inválido"}, 401

    @jwt.expired_token_loader
    def expired_token(_header, _payload):
        return {"error": "La sesión expiró, iniciá sesión de nuevo"}, 401
