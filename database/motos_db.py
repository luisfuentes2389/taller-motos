import sqlite3
from config import ruta_db

def conectar():
    conn = sqlite3.connect(ruta_db())
    conn.row_factory = sqlite3.Row
    return conn

def crear_tabla_motos():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS motos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cliente_id INTEGER NOT NULL,
            marca TEXT NOT NULL,
            modelo TEXT NOT NULL,
            placa TEXT NOT NULL,
            anio INTEGER,
            color TEXT,
            FOREIGN KEY (cliente_id) REFERENCES clientes(id)
        )
    """)
    conn.commit()
    conn.close()

def agregar_moto(cliente_id, marca, modelo, placa, anio, color):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO motos (cliente_id, marca, modelo, placa, anio, color)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (cliente_id, marca, modelo, placa, anio, color))
    conn.commit()
    conn.close()


# --- ESTA ES LA FUNCIÓN NUEVA QUE NECESITAS ---
def obtener_todas_las_motos_con_cliente():
    conn = conectar()
    cursor = conn.cursor()
    # SQL JOIN: Trae los datos de la moto Y el nombre del cliente de una sola vez
    cursor.execute("""
        SELECT 
            m.id, 
            m.cliente_id,
            c.nombre as nombre_cliente, 
            m.marca, 
            m.modelo, 
            m.placa, 
            m.anio, 
            m.color
        FROM motos m
        JOIN clientes c ON m.cliente_id = c.id
    """)
    motos = cursor.fetchall()
    conn.close()
    return motos

# Esta la dejamos por si la usas para filtrar luego

def obtener_motos_por_cliente(cliente_id):
    conn = sqlite3.connect(ruta_db())
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, marca, modelo, placa
        FROM motos
        WHERE cliente_id = ?
    """, (cliente_id,))

    datos = cursor.fetchall()
    conn.close()
    return datos
def eliminar_moto(moto_id):
    conn = sqlite3.connect(ruta_db())
    cursor = conn.cursor()
    cursor.execute("DELETE FROM motos WHERE id = ?", (moto_id,))
    conn.commit()
    conn.close()
