"""Extensiones de Flask.

Este módulo inicializa las extensiones de Flask sin vincularlas a la aplicación.
Esto previene imports circulares y permite usar las extensiones en múltiples módulos.
"""
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS

# Inicializar extensiones
db = SQLAlchemy()
cors = CORS()
