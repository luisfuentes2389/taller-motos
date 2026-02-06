import sqlite3
from config import ruta_db

def crear_tabla_clientes():
    conn = sqlite3.connect(ruta_db())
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

def agregar_cliente(nombre, telefono, email, direccion):
    conn = sqlite3.connect(ruta_db())
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO clientes (nombre, telefono, email, direccion)
        VALUES (?, ?, ?, ?)
    """, (nombre, telefono, email, direccion))
    conn.commit()
    conn.close()

def obtener_clientes():
    conn = sqlite3.connect(ruta_db())
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM clientes ORDER BY nombre")
    datos = cursor.fetchall()
    conn.close()
    return datos
