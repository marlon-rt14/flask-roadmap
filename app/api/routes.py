"""Rutas de la API REST para tareas.

Implementa endpoints RESTful para operaciones CRUD de tareas.
"""
from flask import jsonify, request
from app.api import bp
from app.extensions import db
from app.models import Task


@bp.route("/health", methods=["GET"])
def health():
    """Health check endpoint."""
    return jsonify({"status": "ok", "message": "API is running"})


@bp.route("/tasks", methods=["GET"])
def get_tasks():
    """Obtiene todas las tareas.

    Query params:
        completed (bool, optional): Filtrar por estado de completado (true/false)
        limit (int, optional): Número máximo de tareas a retornar
        offset (int, optional): Número de tareas a saltar (para paginación)

    Returns:
        JSON: Lista de tareas
    """
    # Obtener query params
    completed = request.args.get("completed")
    limit = request.args.get("limit", type=int)
    offset = request.args.get("offset", type=int, default=0)

    # Construir query
    query = Task.query

    # Filtrar por completado si se especifica
    if completed is not None:
        completed_bool = completed.lower() in ["true", "1", "yes"]
        query = query.filter_by(completed=completed_bool)

    # Ordenar por fecha de creación (más recientes primero)
    query = query.order_by(Task.created_at.desc())

    # Aplicar paginación
    if limit:
        query = query.limit(limit)
    query = query.offset(offset)

    # Ejecutar query y convertir a JSON
    tasks = query.all()
    return jsonify({
        "tasks": [task.to_dict() for task in tasks],
        "count": len(tasks)
    })


@bp.route("/tasks/<int:task_id>", methods=["GET"])
def get_task(task_id):
    """Obtiene una tarea específica por ID.

    Args:
        task_id (int): ID de la tarea

    Returns:
        JSON: Datos de la tarea
    """
    task = Task.query.get_or_404(task_id, description=f"Tarea con ID {task_id} no encontrada")
    return jsonify(task.to_dict())


@bp.route("/tasks", methods=["POST"])
def create_task():
    """Crea una nueva tarea.

    Request body (JSON):
        title (str, required): Título de la tarea
        description (str, optional): Descripción de la tarea
        completed (bool, optional): Estado de completado (default: false)

    Returns:
        JSON: Tarea creada con código 201
    """
    data = request.get_json()

    # Validar datos requeridos
    if not data:
        return jsonify({"error": "No se proporcionó ningún dato"}), 400

    if "title" not in data or not data["title"].strip():
        return jsonify({"error": "El campo 'title' es requerido"}), 400

    # Validar longitud del título
    if len(data["title"]) > 200:
        return jsonify({"error": "El título no puede exceder 200 caracteres"}), 400

    # Crear nueva tarea
    task = Task(
        title=data["title"].strip(),
        description=data.get("description", "").strip() or None,
        completed=data.get("completed", False)
    )

    try:
        db.session.add(task)
        db.session.commit()
        return jsonify(task.to_dict()), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": f"Error al crear la tarea: {str(e)}"}), 500


@bp.route("/tasks/<int:task_id>", methods=["PUT"])
def update_task(task_id):
    """Actualiza una tarea existente.

    Args:
        task_id (int): ID de la tarea

    Request body (JSON):
        title (str, optional): Nuevo título
        description (str, optional): Nueva descripción
        completed (bool, optional): Nuevo estado de completado

    Returns:
        JSON: Tarea actualizada
    """
    task = Task.query.get_or_404(task_id, description=f"Tarea con ID {task_id} no encontrada")
    data = request.get_json()

    if not data:
        return jsonify({"error": "No se proporcionó ningún dato"}), 400

    # Actualizar campos proporcionados
    if "title" in data:
        if not data["title"].strip():
            return jsonify({"error": "El título no puede estar vacío"}), 400
        if len(data["title"]) > 200:
            return jsonify({"error": "El título no puede exceder 200 caracteres"}), 400
        task.title = data["title"].strip()

    if "description" in data:
        task.description = data["description"].strip() or None

    if "completed" in data:
        if not isinstance(data["completed"], bool):
            return jsonify({"error": "'completed' debe ser un booleano"}), 400
        task.completed = data["completed"]

    try:
        db.session.commit()
        return jsonify(task.to_dict())
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": f"Error al actualizar la tarea: {str(e)}"}), 500


@bp.route("/tasks/<int:task_id>", methods=["PATCH"])
def patch_task(task_id):
    """Actualiza parcialmente una tarea (alias de PUT).

    Args:
        task_id (int): ID de la tarea

    Request body (JSON): Campos a actualizar

    Returns:
        JSON: Tarea actualizada
    """
    return update_task(task_id)


@bp.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    """Elimina una tarea.

    Args:
        task_id (int): ID de la tarea

    Returns:
        JSON: Mensaje de confirmación con código 200
    """
    task = Task.query.get_or_404(task_id, description=f"Tarea con ID {task_id} no encontrada")

    try:
        db.session.delete(task)
        db.session.commit()
        return jsonify({
            "message": f"Tarea {task_id} eliminada exitosamente",
            "deleted_task": task.to_dict()
        })
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": f"Error al eliminar la tarea: {str(e)}"}), 500


@bp.route("/tasks/<int:task_id>/toggle", methods=["POST"])
def toggle_task(task_id):
    """Alterna el estado de completado de una tarea.

    Args:
        task_id (int): ID de la tarea

    Returns:
        JSON: Tarea actualizada
    """
    task = Task.query.get_or_404(task_id, description=f"Tarea con ID {task_id} no encontrada")

    try:
        task.completed = not task.completed
        db.session.commit()
        return jsonify(task.to_dict())
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": f"Error al actualizar la tarea: {str(e)}"}), 500


@bp.route("/tasks/stats", methods=["GET"])
def get_stats():
    """Obtiene estadísticas de las tareas.

    Returns:
        JSON: Estadísticas (total, completadas, pendientes)
    """
    total = Task.query.count()
    completed = Task.query.filter_by(completed=True).count()
    pending = total - completed

    return jsonify({
        "total": total,
        "completed": completed,
        "pending": pending,
        "completion_rate": round((completed / total * 100) if total > 0 else 0, 2)
    })
