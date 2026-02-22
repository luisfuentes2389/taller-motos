
import sqlite3
from config import ruta_db

def crear_tabla_repuestos():
    conn = sqlite3.connect(ruta_db())
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS repuestos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            codigo TEXT NOT NULL,
            nombre TEXT NOT NULL,
            descripcion TEXT,
            cantidad INTEGER NOT NULL,
            precio REAL NOT NULL,
            stock_minimo INTEGER NOT NULL
        )
    """)

    conn.commit()
    conn.close()

def agregar_repuesto(codigo, nombre, descripcion, cantidad, precio, stock_minimo):
    conn = sqlite3.connect(ruta_db())
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO repuestos (codigo, nombre, descripcion, cantidad, precio, stock_minimo)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (codigo, nombre, descripcion, cantidad, precio, stock_minimo))

    conn.commit()
    conn.close()


def obtener_repuestos():
    conn = sqlite3.connect(ruta_db())
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM repuestos")
    datos = cursor.fetchall()

    conn.close()
    return datos

def ajustar_stock_repuesto(codigo, nueva_cantidad):
    conn = sqlite3.connect(ruta_db())
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE repuestos
        SET cantidad = ?
        WHERE codigo = ?
    """, (nueva_cantidad, codigo))

    conn.commit()
    conn.close()

def eliminar_repuesto(codigo):
    conn = sqlite3.connect(ruta_db())
    cursor = conn.cursor()
    cursor.execute("DELETE FROM repuestos WHERE codigo = ?", (codigo,))
    conn.commit()
    conn.close()

