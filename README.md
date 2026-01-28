# Flask Fase 1 - API de Lista de Tareas

Proyecto de aprendizaje de Flask - Fase 1: Conceptos Básicos

## Descripción

API REST simple para gestionar una lista de tareas (To-Do List) sin base de datos. Los datos se almacenan en memoria durante la ejecución de la aplicación.

## Temas de Flask Fase 1 implementados

- ✅ Instalación y entorno virtual
- ✅ Primera aplicación "Hello World"
- ✅ Rutas y métodos HTTP (GET, POST, PUT, DELETE)
- ✅ Variables dinámicas en la URL (`<int:id>`, `<string:status>`)
- ✅ `jsonify`, `redirect`, `url_for`
- ✅ Manejo de errores con `@app.errorhandler`
- ✅ Debug mode
- ✅ Archivos estáticos con `send_from_directory`

## Requisitos

- Python 3.9+
- pip

## Instalación

1. Clonar el repositorio
2. Crear entorno virtual:
   ```bash
   python -m venv .venv
   ```

3. Activar entorno virtual:
   ```bash
   # macOS/Linux
   source .venv/bin/activate

   # Windows
   .venv\Scripts\activate
   ```

4. Instalar dependencias:
   ```bash
   pip install -r requirements.txt
   ```

5. Copiar archivo de configuración:
   ```bash
   cp .env.example .env
   ```

## Uso

### Ejecutar la aplicación

```bash
# Modo debug (recomendado para desarrollo)
flask --app app run --debug

# O directamente con Python
python app.py
```

La aplicación estará disponible en: `http://127.0.0.1:5000`

### Endpoints de la API

#### 1. Información de la API
```bash
GET /
```

#### 2. Listar todas las tareas
```bash
GET /tasks
```

#### 3. Crear una nueva tarea
```bash
POST /tasks
Content-Type: application/json

{
  "title": "Aprender Flask",
  "description": "Completar la Fase 1 del roadmap"
}
```

#### 4. Obtener una tarea específica
```bash
GET /tasks/<id>
```

#### 5. Actualizar una tarea
```bash
PUT /tasks/<id>
Content-Type: application/json

{
  "title": "Nuevo título",
  "description": "Nueva descripción",
  "completed": true
}
```

#### 6. Eliminar una tarea
```bash
DELETE /tasks/<id>
```

#### 7. Filtrar tareas por estado
```bash
GET /tasks/status/<status>
# status puede ser: "completed" o "pending"
```

#### 8. Archivo estático de ejemplo
```bash
GET /static/info.json
```

### Ejemplos con curl

```bash
# Crear tarea
curl -X POST http://127.0.0.1:5000/tasks \
  -H "Content-Type: application/json" \
  -d '{"title": "Mi primera tarea", "description": "Aprender Flask"}'

# Listar tareas
curl http://127.0.0.1:5000/tasks

# Obtener tarea específica
curl http://127.0.0.1:5000/tasks/1

# Actualizar tarea
curl -X PUT http://127.0.0.1:5000/tasks/1 \
  -H "Content-Type: application/json" \
  -d '{"completed": true}'

# Eliminar tarea
curl -X DELETE http://127.0.0.1:5000/tasks/1

# Filtrar completadas
curl http://127.0.0.1:5000/tasks/status/completed
```

## Estructura del Proyecto

```
flask-advanced/
├── app.py              # Aplicación principal
├── requirements.txt    # Dependencias de Python
├── .env.example       # Ejemplo de variables de entorno
├── .gitignore         # Archivos ignorados por Git
├── README.md          # Este archivo
├── FASE1_REPORTE.md   # Reporte detallado de implementación
└── static/            # Archivos estáticos
    └── info.json      # Ejemplo de archivo estático
```

## Notas de Aprendizaje

- **Almacenamiento en memoria**: Los datos se pierden al reiniciar la aplicación
- **Debug mode**: Detecta cambios automáticamente y muestra errores detallados
- **Error handlers**: Manejo personalizado de errores 404, 405, 500
- **Variables dinámicas**: Captura de parámetros desde la URL
- **Validación básica**: Comprobación de datos requeridos en requests

## Próximos Pasos (Fase 2)

- Plantillas Jinja2
- Formularios con Flask-WTF
- Validación avanzada
- Mensajes flash
- Bootstrap/Tailwind

## Recursos

- [Documentación oficial de Flask](https://flask.palletsprojects.com/)
- [Tutorial Flask Mega](https://blog.miguelgrinberg.com/post/the-flask-mega-tutorial-part-i-hello-world)
