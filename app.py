"""
Flask Fase 1 - API de Lista de Tareas
======================================

Aplicación simple que demuestra todos los conceptos básicos de Flask:
- Rutas y métodos HTTP (GET, POST, PUT, DELETE)
- Variables dinámicas en URLs
- jsonify, redirect, url_for
- Manejo de errores
- Debug mode
- Archivos estáticos
"""

from datetime import datetime
from flask import Flask, jsonify, request, redirect, url_for, send_from_directory
import os
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv()

# Crear instancia de Flask
app = Flask(__name__)
app.config['SECRET_KEY'] = os.getenv('SECRET_KEY', 'dev-secret-key')

# Almacenamiento en memoria (se reinicia con cada ejecución)
tasks = []
next_id = 1


# ============================================================================
# TEMA 2: PRIMERA APLICACIÓN - "HELLO WORLD"
# ============================================================================

@app.route('/')
def index():
    """
    Ruta raíz - Hello World con información de la API.
    Demuestra: Ruta básica con GET (método por defecto)
    """
    return jsonify({
        'message': 'Bienvenido a la API de Tareas - Flask Fase 1',
        'version': '1.0.0',
        'endpoints': {
            'GET /': 'Información de la API',
            'GET /tasks': 'Listar todas las tareas',
            'POST /tasks': 'Crear nueva tarea',
            'GET /tasks/<id>': 'Obtener tarea específica',
            'PUT /tasks/<id>': 'Actualizar tarea',
            'DELETE /tasks/<id>': 'Eliminar tarea',
            'GET /tasks/status/<status>': 'Filtrar por estado (completed/pending)',
            'GET /redirect-example': 'Ejemplo de redirect',
            'GET /static/<filename>': 'Servir archivos estáticos'
        }
    })


# ============================================================================
# TEMA 3: RUTAS Y MÉTODOS HTTP
# ============================================================================

@app.route('/tasks', methods=['GET'])
def get_tasks():
    """
    Listar todas las tareas.
    Demuestra: Método GET explícito, jsonify para respuestas JSON
    """
    return jsonify({
        'success': True,
        'count': len(tasks),
        'tasks': tasks
    }), 200


@app.route('/tasks', methods=['POST'])
def create_task():
    """
    Crear una nueva tarea.
    Demuestra: Método POST, request.get_json(), validación básica
    """
    global next_id

    # Obtener datos del request
    data = request.get_json()

    # Validación básica
    if not data:
        return jsonify({
            'success': False,
            'error': 'No se proporcionaron datos JSON'
        }), 400

    if 'title' not in data:
        return jsonify({
            'success': False,
            'error': 'El campo "title" es requerido'
        }), 400

    # Crear nueva tarea
    new_task = {
        'id': next_id,
        'title': data['title'],
        'description': data.get('description', ''),
        'completed': False,
        'created_at': datetime.now().isoformat()
    }

    tasks.append(new_task)
    next_id += 1

    return jsonify({
        'success': True,
        'message': 'Tarea creada exitosamente',
        'task': new_task
    }), 201


# ============================================================================
# TEMA 4: VARIABLES DINÁMICAS EN LA URL
# ============================================================================

@app.route('/tasks/<int:task_id>', methods=['GET'])
def get_task(task_id):
    """
    Obtener una tarea específica por ID.
    Demuestra: Variable dinámica <int:id> en la URL
    """
    task = find_task_by_id(task_id)

    if not task:
        return jsonify({
            'success': False,
            'error': f'Tarea con id {task_id} no encontrada'
        }), 404

    return jsonify({
        'success': True,
        'task': task
    }), 200


@app.route('/tasks/<int:task_id>', methods=['PUT'])
def update_task(task_id):
    """
    Actualizar una tarea existente.
    Demuestra: Método PUT, variables dinámicas, actualización de datos
    """
    task = find_task_by_id(task_id)

    if not task:
        return jsonify({
            'success': False,
            'error': f'Tarea con id {task_id} no encontrada'
        }), 404

    data = request.get_json()

    if not data:
        return jsonify({
            'success': False,
            'error': 'No se proporcionaron datos para actualizar'
        }), 400

    # Actualizar campos
    if 'title' in data:
        task['title'] = data['title']
    if 'description' in data:
        task['description'] = data['description']
    if 'completed' in data:
        task['completed'] = data['completed']

    return jsonify({
        'success': True,
        'message': 'Tarea actualizada exitosamente',
        'task': task
    }), 200


@app.route('/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    """
    Eliminar una tarea.
    Demuestra: Método DELETE
    """
    global tasks

    task = find_task_by_id(task_id)

    if not task:
        return jsonify({
            'success': False,
            'error': f'Tarea con id {task_id} no encontrada'
        }), 404

    tasks = [t for t in tasks if t['id'] != task_id]

    return jsonify({
        'success': True,
        'message': f'Tarea {task_id} eliminada exitosamente'
    }), 200


@app.route('/tasks/status/<string:status>', methods=['GET'])
def get_tasks_by_status(status):
    """
    Filtrar tareas por estado.
    Demuestra: Variable dinámica <string:status> en la URL
    """
    # Validar status
    valid_statuses = ['completed', 'pending']

    if status not in valid_statuses:
        return jsonify({
            'success': False,
            'error': f'Estado inválido. Use: {", ".join(valid_statuses)}'
        }), 400

    # Filtrar tareas
    is_completed = (status == 'completed')
    filtered_tasks = [t for t in tasks if t['completed'] == is_completed]

    return jsonify({
        'success': True,
        'status': status,
        'count': len(filtered_tasks),
        'tasks': filtered_tasks
    }), 200


# ============================================================================
# TEMA 5: REDIRECT Y URL_FOR
# ============================================================================

@app.route('/redirect-example')
def redirect_example():
    """
    Ejemplo de redirección usando redirect() y url_for().
    Demuestra: redirect, url_for para generar URLs dinámicamente
    """
    # Redirigir a la ruta de tareas usando url_for
    # url_for genera la URL basándose en el nombre de la función
    return redirect(url_for('get_tasks'))


@app.route('/old-tasks')
def old_tasks():
    """
    Ruta obsoleta que redirige a la nueva.
    Demuestra: Caso de uso real de redirect
    """
    return redirect(url_for('get_tasks'), code=301)  # Permanent redirect


# ============================================================================
# TEMA 6: MANEJO DE ERRORES
# ============================================================================

@app.errorhandler(404)
def not_found_error(error):
    """
    Manejador personalizado para errores 404 (Not Found).
    Demuestra: @app.errorhandler para personalizar respuestas de error
    """
    return jsonify({
        'success': False,
        'error': 'Recurso no encontrado',
        'status_code': 404,
        'message': 'La ruta solicitada no existe en esta API'
    }), 404


@app.errorhandler(405)
def method_not_allowed_error(error):
    """
    Manejador para errores 405 (Method Not Allowed).
    Demuestra: Manejo de métodos HTTP no permitidos
    """
    return jsonify({
        'success': False,
        'error': 'Método no permitido',
        'status_code': 405,
        'message': f'El método {request.method} no está permitido para esta ruta'
    }), 405


@app.errorhandler(500)
def internal_error(error):
    """
    Manejador para errores 500 (Internal Server Error).
    Demuestra: Manejo de errores del servidor
    """
    return jsonify({
        'success': False,
        'error': 'Error interno del servidor',
        'status_code': 500,
        'message': 'Ocurrió un error inesperado. Por favor, intente nuevamente.'
    }), 500


# ============================================================================
# TEMA 8: ARCHIVOS ESTÁTICOS
# ============================================================================

@app.route('/static/<path:filename>')
def serve_static(filename):
    """
    Servir archivos estáticos personalizados.
    Demuestra: send_from_directory para servir archivos

    Nota: Flask sirve automáticamente archivos de la carpeta 'static/',
    pero esta ruta demuestra cómo hacerlo manualmente con send_from_directory.
    """
    static_folder = os.path.join(app.root_path, 'static')

    # Verificar si el archivo existe
    if not os.path.exists(os.path.join(static_folder, filename)):
        return jsonify({
            'success': False,
            'error': f'Archivo {filename} no encontrado'
        }), 404

    return send_from_directory(static_folder, filename)


# ============================================================================
# FUNCIONES AUXILIARES
# ============================================================================

def find_task_by_id(task_id):
    """Buscar una tarea por su ID."""
    for task in tasks:
        if task['id'] == task_id:
            return task
    return None


# ============================================================================
# TEMA 7: DEBUG MODE
# ============================================================================

if __name__ == '__main__':
    """
    Ejecutar la aplicación en modo debug.

    Debug mode proporciona:
    - Recarga automática al detectar cambios en el código
    - Debugger interactivo en el navegador cuando hay errores
    - Mensajes de error detallados

    IMPORTANTE: NUNCA usar debug=True en producción por razones de seguridad
    """

    # Agregar algunas tareas de ejemplo para pruebas
    print("🚀 Iniciando Flask API - Fase 1")
    print("📝 Cargando tareas de ejemplo...")

    tasks.extend([
        {
            'id': 1,
            'title': 'Aprender Flask básico',
            'description': 'Completar la Fase 1 del roadmap de Flask',
            'completed': False,
            'created_at': datetime.now().isoformat()
        },
        {
            'id': 2,
            'title': 'Entender routing y métodos HTTP',
            'description': 'Practicar GET, POST, PUT, DELETE',
            'completed': True,
            'created_at': datetime.now().isoformat()
        },
        {
            'id': 3,
            'title': 'Implementar manejo de errores',
            'description': 'Crear error handlers personalizados',
            'completed': False,
            'created_at': datetime.now().isoformat()
        }
    ])

    next_id = 4

    print(f"✅ {len(tasks)} tareas cargadas")
    print("\n📚 Documentación de endpoints: http://127.0.0.1:5001/")
    print("🔧 Debug mode: ACTIVADO\n")

    # Ejecutar aplicación
    # host='0.0.0.0' permite acceso desde otras máquinas en la red
    # debug=True activa el modo de desarrollo con recarga automática
    app.run(host='127.0.0.1', port=5001, debug=True)
