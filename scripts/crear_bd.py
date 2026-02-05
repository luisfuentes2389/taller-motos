import sqlite3

# Crear / conectar base de datos
conn = sqlite3.connect("taller.db")
cursor = conn.cursor()

# Tabla de usuarios
cursor.execute("""
CREATE TABLE IF NOT EXISTS usuarios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    usuario TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,
    rol TEXT DEFAULT 'admin'
)
""")

conn.commit()
conn.close()

print("Base de datos y tabla usuarios creadas correctamente")
