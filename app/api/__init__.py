"""Blueprint de API REST.

Este módulo contiene el blueprint para los endpoints de la API REST.
"""
from flask import Blueprint

bp = Blueprint("api", __name__)

# Importar rutas después de crear el blueprint para evitar imports circulares
from app.api import routes
