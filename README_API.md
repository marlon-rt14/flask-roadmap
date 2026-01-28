# API REST de Tareas

API RESTful para gestión de tareas construida con Flask 3.1, siguiendo el patrón Application Factory y mejores prácticas.

## 🚀 Características

- ✅ CRUD completo de tareas
- ✅ Validación de datos
- ✅ Manejo de errores robusto
- ✅ Paginación y filtrado
- ✅ Estadísticas de tareas
- ✅ CORS habilitado
- ✅ Patrón Application Factory
- ✅ Arquitectura con Blueprints
- ✅ SQLAlchemy ORM

## 📋 Requisitos

- Python 3.9+
- pip o virtualenv

## 🔧 Instalación

### 1. Clonar el repositorio

```bash
cd flask-advanced
```

### 2. Crear y activar entorno virtual

```bash
# Crear entorno virtual
python3 -m venv .venv

# Activar (macOS/Linux)
source .venv/bin/activate

# Activar (Windows)
.venv\Scripts\activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Configurar variables de entorno

```bash
# Copiar archivo de ejemplo
cp .env.example .env

# Editar .env con tus configuraciones
```

### 5. Ejecutar la aplicación

#### Modo desarrollo (con Flask):

```bash
flask --app run run --debug
```

#### Modo desarrollo (con Python):

```bash
python run.py
```

#### Modo producción (con Gunicorn):

```bash
gunicorn -w 4 -b 0.0.0.0:5000 run:app
```

La API estará disponible en: `http://localhost:5000`

## 📚 Endpoints

### Health Check

#### `GET /`
Información general de la API.

**Respuesta:**
```json
{
  "message": "Task API",
  "version": "1.0.0",
  "endpoints": {
    "health": "/api/v1/health",
    "tasks": "/api/v1/tasks"
  }
}
```

#### `GET /health` o `GET /api/v1/health`
Verifica que la API esté funcionando.

**Respuesta:**
```json
{
  "status": "ok",
  "message": "API is running"
}
```

---

### Tareas

Base URL: `/api/v1/tasks`

#### `GET /api/v1/tasks`
Obtiene todas las tareas.

**Query Parameters:**
- `completed` (boolean, opcional): Filtrar por estado (`true` o `false`)
- `limit` (int, opcional): Número máximo de resultados
- `offset` (int, opcional): Número de resultados a saltar (paginación)

**Ejemplos:**
```bash
# Todas las tareas
curl http://localhost:5000/api/v1/tasks

# Solo tareas completadas
curl http://localhost:5000/api/v1/tasks?completed=true

# Primeras 5 tareas
curl http://localhost:5000/api/v1/tasks?limit=5

# Paginación: 5 tareas, saltar las primeras 10
curl http://localhost:5000/api/v1/tasks?limit=5&offset=10
```

**Respuesta:**
```json
{
  "tasks": [
    {
      "id": 1,
      "title": "Comprar leche",
      "description": "Comprar leche desnatada en el supermercado",
      "completed": false,
      "created_at": "2026-01-26T10:30:00",
      "updated_at": "2026-01-26T10:30:00"
    }
  ],
  "count": 1
}
```

---

#### `GET /api/v1/tasks/<id>`
Obtiene una tarea específica.

**Ejemplo:**
```bash
curl http://localhost:5000/api/v1/tasks/1
```

**Respuesta:**
```json
{
  "id": 1,
  "title": "Comprar leche",
  "description": "Comprar leche desnatada en el supermercado",
  "completed": false,
  "created_at": "2026-01-26T10:30:00",
  "updated_at": "2026-01-26T10:30:00"
}
```

**Error (404):**
```json
{
  "error": "404 Not Found: Tarea con ID 999 no encontrada"
}
```

---

#### `POST /api/v1/tasks`
Crea una nueva tarea.

**Body (JSON):**
```json
{
  "title": "Comprar leche",
  "description": "Comprar leche desnatada en el supermercado",
  "completed": false
}
```

**Campos:**
- `title` (string, **requerido**): Título de la tarea (máx. 200 caracteres)
- `description` (string, opcional): Descripción de la tarea
- `completed` (boolean, opcional): Estado inicial (default: `false`)

**Ejemplo:**
```bash
curl -X POST http://localhost:5000/api/v1/tasks \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Comprar leche",
    "description": "Comprar leche desnatada",
    "completed": false
  }'
```

**Respuesta (201):**
```json
{
  "id": 1,
  "title": "Comprar leche",
  "description": "Comprar leche desnatada",
  "completed": false,
  "created_at": "2026-01-26T10:30:00",
  "updated_at": "2026-01-26T10:30:00"
}
```

**Errores:**
- `400`: Falta el campo `title` o está vacío
- `400`: Título excede 200 caracteres

---

#### `PUT /api/v1/tasks/<id>` o `PATCH /api/v1/tasks/<id>`
Actualiza una tarea existente.

**Body (JSON):** Campos a actualizar
```json
{
  "title": "Comprar leche y pan",
  "description": "Nueva descripción",
  "completed": true
}
```

**Ejemplo:**
```bash
curl -X PUT http://localhost:5000/api/v1/tasks/1 \
  -H "Content-Type: application/json" \
  -d '{
    "completed": true
  }'
```

**Respuesta:**
```json
{
  "id": 1,
  "title": "Comprar leche y pan",
  "description": "Nueva descripción",
  "completed": true,
  "created_at": "2026-01-26T10:30:00",
  "updated_at": "2026-01-26T11:45:00"
}
```

---

#### `DELETE /api/v1/tasks/<id>`
Elimina una tarea.

**Ejemplo:**
```bash
curl -X DELETE http://localhost:5000/api/v1/tasks/1
```

**Respuesta:**
```json
{
  "message": "Tarea 1 eliminada exitosamente",
  "deleted_task": {
    "id": 1,
    "title": "Comprar leche",
    "description": "Comprar leche desnatada",
    "completed": false,
    "created_at": "2026-01-26T10:30:00",
    "updated_at": "2026-01-26T10:30:00"
  }
}
```

---

#### `POST /api/v1/tasks/<id>/toggle`
Alterna el estado de completado de una tarea.

**Ejemplo:**
```bash
curl -X POST http://localhost:5000/api/v1/tasks/1/toggle
```

**Respuesta:**
```json
{
  "id": 1,
  "title": "Comprar leche",
  "description": "Comprar leche desnatada",
  "completed": true,
  "created_at": "2026-01-26T10:30:00",
  "updated_at": "2026-01-26T11:50:00"
}
```

---

#### `GET /api/v1/tasks/stats`
Obtiene estadísticas de las tareas.

**Ejemplo:**
```bash
curl http://localhost:5000/api/v1/tasks/stats
```

**Respuesta:**
```json
{
  "total": 10,
  "completed": 6,
  "pending": 4,
  "completion_rate": 60.0
}
```

---

## 🏗️ Estructura del Proyecto

```
flask-advanced/
├── app/
│   ├── __init__.py          # Application Factory
│   ├── extensions.py        # Extensiones de Flask (db, cors)
│   ├── models.py            # Modelos SQLAlchemy (Task)
│   └── api/
│       ├── __init__.py      # Blueprint API
│       └── routes.py        # Endpoints REST
├── tests/                   # Tests (pytest)
├── config.py                # Configuraciones (dev, test, prod)
├── run.py                   # Punto de entrada
├── requirements.txt         # Dependencias
├── .env                     # Variables de entorno (no incluir en git)
└── .env.example             # Ejemplo de .env
```

## 🧪 Testing

```bash
# Instalar dependencias de testing (ya incluidas en requirements.txt)
pip install pytest pytest-cov

# Ejecutar tests
pytest

# Ejecutar con cobertura
pytest --cov=app tests/
```

## 🐳 Docker (Opcional)

```dockerfile
FROM python:3.12-slim

WORKDIR /app
COPY . .

RUN pip install --no-cache-dir -r requirements.txt

EXPOSE 5000
CMD ["gunicorn", "-w", "4", "-b", "0.0.0.0:5000", "run:app"]
```

**Construir y ejecutar:**
```bash
docker build -t task-api .
docker run -p 5000:5000 task-api
```

## 🔒 Seguridad

- ✅ SECRET_KEY configurable por entorno
- ✅ CORS configurado (solo `/api/*`)
- ✅ Validación de datos en todos los endpoints
- ✅ Manejo de errores SQL con rollback
- ✅ Límite de tamaño de request (16MB)

## 📝 Base de Datos

Por defecto usa SQLite (`tasks.db`). Para cambiar a PostgreSQL:

```bash
# Instalar driver
pip install psycopg2-binary

# Configurar en .env
DATABASE_URL=postgresql://usuario:contraseña@localhost/tasks_db
```

## 🚀 Despliegue en Producción

### Configuración recomendada:

1. **Usar PostgreSQL** en lugar de SQLite
2. **Configurar SECRET_KEY** fuerte y única
3. **Usar Gunicorn** con múltiples workers
4. **Configurar proxy reverso** (Nginx/Caddy)
5. **Habilitar HTTPS**
6. **Configurar logs**
7. **Monitoreo** (Sentry, etc.)

### Ejemplo con Gunicorn:

```bash
# Instalar gunicorn
pip install gunicorn

# Ejecutar con 4 workers
gunicorn -w 4 -b 0.0.0.0:8000 run:app
```

## 📖 Próximas Mejoras

- [ ] Autenticación con JWT
- [ ] Rate limiting
- [ ] Tests unitarios completos
- [ ] Documentación OpenAPI/Swagger
- [ ] Migraciones con Flask-Migrate
- [ ] Caché con Redis
- [ ] Búsqueda de tareas
- [ ] Categorías/Etiquetas

## 🤝 Contribuir

1. Fork el proyecto
2. Crea una rama para tu feature (`git checkout -b feature/nueva-funcionalidad`)
3. Commit tus cambios (`git commit -m 'Añadir nueva funcionalidad'`)
4. Push a la rama (`git push origin feature/nueva-funcionalidad`)
5. Abre un Pull Request

## 📄 Licencia

Este proyecto es parte del roadmap de aprendizaje de Flask.

## 📧 Contacto

Para preguntas o sugerencias, abre un issue en el repositorio.

---

**Desarrollado con Flask 3.1.2** 🐍
