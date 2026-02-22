import sqlite3
from config import ruta_db

def conectar():
    """Función para no repetir código de conexión"""
    conn = sqlite3.connect(ruta_db()) # Asegúrate si ruta_db lleva () o no en tu config
    conn.row_factory = sqlite3.Row     # ¡Importante para usar nombres!
    return conn

def crear_tabla_clientes():
    conn = conectar()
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
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO clientes (nombre, telefono, email, direccion)
        VALUES (?, ?, ?, ?)
    """, (nombre, telefono, email, direccion))
    conn.commit()
    conn.close()

def obtener_clientes():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM clientes")
    datos = cursor.fetchall()

    conn.close()
    return datos

def eliminar_cliente(cliente_id):
    conn = sqlite3.connect(ruta_db())
    cursor = conn.cursor()
    cursor.execute("DELETE FROM clientes WHERE id = ?", (cliente_id,))
    conn.commit()
    conn.close()


