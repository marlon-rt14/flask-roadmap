
### Nivel 0 – Prerrequisitos (1–3 semanas)
Antes de tocar Flask, necesitas estar cómodo con:

- Python básico-intermedio  
  → Variables, listas, diccionarios, funciones, clases (OOP básico), módulos  
  → Manejo de excepciones, context managers (`with`)  
  → List/dict comprehensions, lambda, *args/**kwargs  

### Fase 1 – Flask Básico (2–4 semanas)
Objetivo: Entender cómo funciona Flask y crear aplicaciones pequeñas

Temas esenciales:

1. Instalación y entorno virtual (`venv` + `pip`)
2. Primera aplicación: “Hello World”
3. Rutas y métodos HTTP (`@app.route`, GET/POST)
4. Variables dinámicas en la URL (`<int:id>`, `<string:nombre>`)
5. `return`, `jsonify`, `redirect`, `url_for`
6. Manejo de errores (`@app.errorhandler`)
7. Debug mode y debugger
8. Archivos estáticos (`static/`) y `send_from_directory`

Proyectos pequeños recomendados:

- Lista de tareas simple (sin base de datos)


### Fase 2 – Plantillas y formularios (2–3 semanas)

Temas clave:

- Jinja2 (herencia, includes, macros, filtros, bloques)
- `render_template()`, pasar variables al template
- Flask-WTF → formularios con validación
- CSRF protection
- Mensajes flash (`flash()`)
- Bootstrap 5 / Tailwind + Flask (o Bulma)

Proyecto recomendado:

- Blog personal básico (crear, listar, editar posts)

### Fase 3 – Bases de datos y ORM (3–5 semanas)

Temas importantes:

- SQLAlchemy (ORM más usado con Flask)
- Flask-SQLAlchemy
- Modelos, relaciones (1:N, N:N)
- Migraciones con **Flask-Migrate** + Alembic
- SQLite → PostgreSQL (recomendado pasar a Postgres pronto)
- CRUD completo

Proyecto fuerte:

- Sistema de tareas (To-Do) con usuarios y categorías
- Blog con comentarios y categorías

### Fase 4 – Autenticación y seguridad (2–4 semanas)

Temas clave:

- Flask-Login (login, logout, current_user)
- Flask-Bcrypt o Werkzeug para hashear contraseñas
- Registro + login + “recordarme”
- Protección de rutas (`@login_required`)
- Roles básicos (admin / usuario)

Proyecto:

- Sistema de gestión de usuarios + dashboard privado

### Fase 5 – APIs REST + estructura profesional (3–6 semanas)

Temas importantes:

- Blueprints (modularización real)
- API con `jsonify` + códigos de estado HTTP
- Flask-RESTful o Flask-RESTX (o solo vanilla)
- Autenticación en API → JWT (Flask-JWT-Extended)
- Validación de datos (Marshmallow o Pydantic)
- Rate limiting (Flask-Limiter)
- CORS

Proyecto recomendado:

- API RESTful completa (ej: API de películas, recetas, tienda online)
- API + frontend en Vue/React o HTMX

### Fase 6 – Temas avanzados / producción (4–8 semanas)

Elige según tus objetivos:

- Testing (pytest + Flask.testing)
- Docker + docker-compose
- Deploy (Render.com, Railway, Fly.io, Vercel, Heroku alternativo)
- Gunicorn + Nginx / Caddy
- CI/CD básico (GitHub Actions)
- Celery + Redis (tareas asíncronas)
- WebSockets (Flask-SocketIO)
- Caché (Flask-Caching + Redis)
- Microservicios básicos

Proyectos finales recomendados (portfolio):

1. Sistema de reservas (restaurante, citas médicas)
2. E-commerce pequeño (carrito sin pasarela real)
3. Dashboard de análisis (conectar con API externa)
4. Aplicación tipo Trello/Notion simple
5. API + frontend SPA (Vue 3 / React)
