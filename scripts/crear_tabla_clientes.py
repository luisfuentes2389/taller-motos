import sqlite3

conn = sqlite3.connect("taller.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS clientes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre TEXT NOT NULL,
    telefono TEXT,
    email TEXT,
    direccion TEXT
)
""")

conn.commit()
conn.close()

print("Tabla clientes creada correctamente")
