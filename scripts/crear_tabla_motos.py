import sqlite3

conn = sqlite3.connect("taller.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS motos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    cliente_id INTEGER NOT NULL,
    marca TEXT NOT NULL,
    modelo TEXT NOT NULL,
    placa TEXT UNIQUE,
    anio TEXT,
    color TEXT,
    FOREIGN KEY (cliente_id) REFERENCES clientes(id)
)
""")

conn.commit()
conn.close()

print("Tabla motos creada correctamente")