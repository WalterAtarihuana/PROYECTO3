
# Student Portal Flask (Demo Seguro)

Proyecto base inspirado en el portal de pagos/estudiante. Incluye:
- Flask + SQLite
- Inicio de sesión con contraseñas hasheadas (Flask-Login)
- Formularios con CSRF (Flask-WTF)
- Rate limiting básico (Flask-Limiter)
- Estructura lista para ampliar módulos (pagos, historial, biblioteca, etc.)

## Requisitos
- Python 3.10+ recomendado
- Pip

## Instalación rápida

```bash
# 1) Descomprimir el ZIP
unzip student_portal_flask.zip
cd student_portal_flask

# 2) Crear entorno virtual (opcional pero recomendado)
python -m venv .venv
# Windows:
.venv\Scripts\activate
# Linux/Mac:
source .venv/bin/activate

# 3) Instalar dependencias
pip install -r requirements.txt

# 4) Variables y base de datos
# (El archivo .env ya contiene SECRET_KEY y sqlite)
# La base se crea sola en el primer arranque con usuarios demo.

# 5) Ejecutar en localhost
python run.py
# Abrir http://127.0.0.1:5000

# Usuario demo:
#   admin@academia.com
#   Passw0rd!
```

## Seguridad incluida
- Sesiones seguras y login requerido en rutas internas.
- CSRF para todos los formularios.
- Rate limiting para /login (evita fuerza bruta).
- Hash de contraseñas con Werkzeug.
- Separación por Blueprints (auth, dashboard).

> Este proyecto es educativo. Agrega HTTPS detrás de un proxy, auditoría de logs, validaciones adicionales y manejo de roles para producción.
