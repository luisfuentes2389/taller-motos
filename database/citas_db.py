# import sqlite3
# from config import ruta_db

# def obtener_citas():
#     conn = sqlite3.connect(ruta_db())
#     cursor = conn.cursor()
#     cursor.execute("""
#         SELECT id, cliente_id, moto_id, fecha, hora, motivo
#         FROM citas
#     """)
#     datos = cursor.fetchall()
#     conn.close()
#     return datos

# def agregar_cita(cliente_id, moto_id, fecha, hora, motivo):
#     conn = sqlite3.connect(ruta_db())
#     cursor = conn.cursor()
#     cursor.execute("""
#         INSERT INTO citas (cliente_id, moto_id, fecha, hora, motivo)
#         VALUES (?, ?, ?, ?, ?)
#     """, (cliente_id, moto_id, fecha, hora, motivo))
#     conn.commit()
#     conn.close()
import sqlite3
from config import ruta_db

def crear_tabla_citas():
    conn = sqlite3.connect(ruta_db())
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS citas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cliente_id INTEGER,
            moto TEXT,
            fecha TEXT,
            hora TEXT,
            motivo TEXT
        )
    """)
    conn.commit()
    conn.close()

def agregar_cita(cliente_id, moto, fecha, hora, motivo):
    conn = sqlite3.connect(ruta_db())
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO citas (cliente_id, moto, fecha, hora, motivo)
        VALUES (?, ?, ?, ?, ?)
    """, (cliente_id, moto, fecha, hora, motivo))
    conn.commit()
    conn.close()

def obtener_citas():
    conn = sqlite3.connect(ruta_db())
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM citas")
    datos = cursor.fetchall()
    conn.close()
    return datos
