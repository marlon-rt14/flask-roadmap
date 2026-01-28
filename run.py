"""Punto de entrada de la aplicación Flask.

Ejecuta la aplicación en modo desarrollo.
Para producción, usar Gunicorn: gunicorn -w 4 run:app
"""
from app import create_app

# Crear instancia de la aplicación
app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)
