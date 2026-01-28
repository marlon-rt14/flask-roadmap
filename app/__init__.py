"""Application Factory para Flask.

Este módulo implementa el patrón Application Factory, que permite
crear múltiples instancias de la aplicación con diferentes configuraciones.
"""
import os
from flask import Flask
from config import config


def create_app(config_name=None):
    """Crea y configura la aplicación Flask.

    Args:
        config_name: Nombre de la configuración a usar ('development', 'testing', 'production').
                    Si es None, usa FLASK_ENV de las variables de entorno o 'development' por defecto.

    Returns:
        Flask: Instancia de la aplicación configurada.
    """
    app = Flask(__name__)

    # Determinar configuración
    if config_name is None:
        config_name = os.environ.get("FLASK_ENV", "development")

    # Cargar configuración
    app.config.from_object(config[config_name])

    # Inicializar extensiones
    from app.extensions import db, cors

    db.init_app(app)
    cors.init_app(app, resources={r"/api/*": {"origins": "*"}})

    # Registrar blueprints
    from app.api import bp as api_bp
    app.register_blueprint(api_bp, url_prefix="/api/v1")

    # Crear tablas de base de datos
    with app.app_context():
        db.create_all()

    # Ruta de health check
    @app.route("/")
    def index():
        return {
            "message": "Task API",
            "version": "1.0.0",
            "endpoints": {
                "health": "/api/v1/health",
                "tasks": "/api/v1/tasks"
            }
        }

    @app.route("/health")
    def health():
        return {"status": "ok"}

    return app
