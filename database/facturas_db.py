import sqlite3
from config import ruta_db

def crear_tabla_facturas():
    conn = sqlite3.connect(ruta_db())
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS facturas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cliente_id INTEGER,
            total REAL,
            fecha TEXT,
            estado TEXT
        )
    """)
    conn.commit()
    conn.close()

def agregar_factura(cliente_id, total, fecha, estado="Pagada"):
    conn = sqlite3.connect(ruta_db())
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO facturas (cliente_id, total, fecha, estado)
        VALUES (?, ?, ?, ?)
    """, (cliente_id, total, fecha, estado))
    conn.commit()
    conn.close()

def obtener_facturas():
    conn = sqlite3.connect(ruta_db())
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM facturas")
    datos = cursor.fetchall()
    conn.close()
    return datos
