# import sqlite3
# from config import ruta_db

# def obtener_repuestos():
#     conn = sqlite3.connect(ruta_db())
#     cursor = conn.cursor()
#     cursor.execute("SELECT * FROM repuestos")
#     datos = cursor.fetchall()
#     conn.close()
#     return datos

# def agregar_repuesto(nombre, cantidad, precio):
#     conn = sqlite3.connect(ruta_db())
#     cursor = conn.cursor()
#     cursor.execute("""
#         INSERT INTO repuestos (nombre, cantidad, precio)
#         VALUES (?, ?, ?)
#     """, (nombre, cantidad, precio))
#     conn.commit()
#     conn.close()
import sqlite3
from config import ruta_db

def crear_tabla_repuestos():
    conn = sqlite3.connect(ruta_db())
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS repuestos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            cantidad INTEGER NOT NULL,
            precio REAL NOT NULL
        )
    """)
    conn.commit()
    conn.close()

def agregar_repuesto(nombre, cantidad, precio):
    conn = sqlite3.connect(ruta_db())
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO repuestos (nombre, cantidad, precio)
        VALUES (?, ?, ?)
    """, (nombre, cantidad, precio))
    conn.commit()
    conn.close()

def obtener_repuestos():
    conn = sqlite3.connect(ruta_db())
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM repuestos")
    datos = cursor.fetchall()
    conn.close()
    return datos
