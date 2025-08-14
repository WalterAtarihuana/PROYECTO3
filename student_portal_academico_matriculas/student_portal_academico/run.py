from app import create_app

# Crear instancia de la app
app = create_app()

# Configuración de seguridad para cookies
app.config['SESSION_COOKIE_HTTPONLY'] = True # Evita acceso desde JS
app.config['SESSION_COOKIE_SECURE'] = False  # Cambia a True solo en HTTPS
app.config['REMEMBER_COOKIE_HTTPONLY'] = True
app.config['REMEMBER_COOKIE_SECURE'] = False # Cambia a True solo en HTTPS

if __name__ == "__main__":
    # 127.0.0.1 para localhost, 0.0.0.0 si quieres acceso desde LAN
    app.run(host="127.0.0.1", port=5000, debug=True)
