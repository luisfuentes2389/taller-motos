import sqlite3
from config import ruta_db

def crear_tabla_servicios():
    conn = sqlite3.connect(ruta_db())
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS servicios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tipo TEXT NOT NULL,
            costo REAL NOT NULL,
            estado TEXT DEFAULT 'Pendiente'
        )
    """)
    conn.commit()
    conn.close()

def agregar_servicio(tipo, costo, estado="Pendiente"):
    conn = sqlite3.connect(ruta_db())
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO servicios (tipo, costo, estado)
        VALUES (?, ?, ?)
    """, (tipo, costo, estado))
    conn.commit()
    conn.close()

def obtener_servicios():
    conn = sqlite3.connect(ruta_db())
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM servicios")
    datos = cursor.fetchall()
    conn.close()
    return datos
