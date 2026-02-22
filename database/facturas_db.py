import sqlite3
from config import ruta_db

def crear_tabla_facturas():
    conn = sqlite3.connect(ruta_db())
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS facturas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cliente_id INTEGER NOT NULL,
            servicio_id INTEGER NOT NULL,
            subtotal REAL NOT NULL,
            iva REAL NOT NULL,
            total REAL NOT NULL,
            fecha TEXT NOT NULL,
            estado TEXT NOT NULL,
            FOREIGN KEY (servicio_id) REFERENCES servicios(id)
        )
    """)

    conn.commit()
    conn.close()


def agregar_factura(cliente_id, servicio_id, subtotal, iva, total, fecha, estado="Pagada"):
    conn = sqlite3.connect(ruta_db())
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO facturas (cliente_id, servicio_id, subtotal, iva, total, fecha, estado)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (cliente_id, servicio_id, subtotal, iva, total, fecha, estado))

    conn.commit()
    conn.close()


def obtener_facturas():
    conn = sqlite3.connect(ruta_db())
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute("""
        SELECT 
            facturas.id,
            facturas.fecha,
            clientes.nombre AS nombre_cliente,
            servicios.tipo AS tipo_servicio,
            facturas.subtotal,
            facturas.iva,
            facturas.total,
            facturas.estado
        FROM facturas
        JOIN clientes ON facturas.cliente_id = clientes.id
        JOIN servicios ON facturas.servicio_id = servicios.id
    """)

    datos = cursor.fetchall()
    conn.close()
    return datos
