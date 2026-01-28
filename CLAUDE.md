# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Repository Overview

This is a Flask learning roadmap repository containing a structured curriculum for learning Flask web development from basics to advanced topics. The primary documentation is in Spanish.

**Current State:** Documentation/planning phase - the [roadmap.md](roadmap.md) file contains the learning plan, but no application code has been implemented yet.

## Environment Setup

**Python Version:** Python 3.9.6

**Virtual Environment:**
```bash
# Activate the virtual environment
source .venv/bin/activate  # On macOS/Linux
.venv\Scripts\activate     # On Windows

# Install dependencies (when requirements.txt is created)
pip install -r requirements.txt
```

## Learning Roadmap Structure

The curriculum is divided into 6 phases, each building on the previous:

### Fase 1 – Flask Básico (2-4 weeks)
Foundation: Routes, HTTP methods, dynamic URLs, error handling, static files
- **Key Concepts:** `@app.route`, GET/POST, `<int:id>`, `jsonify`, `redirect`, `url_for`

### Fase 2 – Plantillas y Formularios (2-3 weeks)
Templates and forms: Jinja2, Flask-WTF, CSRF protection, flash messages
- **Key Technologies:** Jinja2, Flask-WTF, Bootstrap 5/Tailwind

### Fase 3 – Bases de Datos y ORM (3-5 weeks)
Database layer: SQLAlchemy, migrations, relationships, CRUD operations
- **Key Technologies:** Flask-SQLAlchemy, Flask-Migrate, Alembic
- **Database Progression:** SQLite → PostgreSQL

### Fase 4 – Autenticación y Seguridad (2-4 weeks)
Authentication: User management, login/logout, password hashing, route protection
- **Key Technologies:** Flask-Login, Flask-Bcrypt, Werkzeug
- **Key Concepts:** `@login_required`, role-based access control

### Fase 5 – APIs REST + Estructura Profesional (3-6 weeks)
Professional structure: Blueprints, RESTful APIs, JWT authentication, validation
- **Key Technologies:** Flask-RESTful/Flask-RESTX, Flask-JWT-Extended, Marshmallow/Pydantic, Flask-Limiter
- **Architecture Pattern:** Blueprint-based modular structure

### Fase 6 – Temas Avanzados / Producción (4-8 weeks)
Production readiness: Testing, Docker, deployment, async tasks, WebSockets, caching
- **Key Technologies:** pytest, Docker, Gunicorn, Nginx/Caddy, Celery, Redis, Flask-SocketIO, Flask-Caching

## Development Workflow (To Be Implemented)

As code is added to this repository, standard Flask development patterns should be followed:

**Running the Application:**
```bash
# Development mode
flask --app app run --debug

# Or with python
python app.py
```

**Database Migrations (when Flask-Migrate is added):**
```bash
# Initialize migrations
flask db init

# Create migration
flask db migrate -m "description"

# Apply migration
flask db upgrade
```

**Testing (when pytest is added):**
```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=app tests/

# Run specific test file
pytest tests/test_specific.py
```

## Architecture Guidance

When implementing examples for this roadmap:

**Project Structure Evolution:**
- **Phases 1-2:** Single-file application (`app.py`)
- **Phases 3-4:** Basic structure with models (`app.py`, `models.py`, `forms.py`)
- **Phase 5+:** Blueprint-based modular architecture:
  ```
  app/
  ├── __init__.py          # Application factory
  ├── models/              # Database models
  ├── routes/              # Blueprint routes
  ├── services/            # Business logic
  ├── templates/           # Jinja2 templates
  ├── static/              # CSS, JS, images
  └── config.py            # Configuration
  ```

**Key Architectural Patterns:**
- **Application Factory Pattern:** Use `create_app()` for flexibility and testing
- **Blueprints:** Organize routes by feature/resource (e.g., `auth`, `api`, `admin`)
- **Layered Architecture:** Separate routes, business logic, and data access
- **Configuration Management:** Environment-based config (development, testing, production)

## Language Note

The roadmap documentation is written in Spanish. Code, comments, and technical documentation should follow the user's language preference when implementing examples.
