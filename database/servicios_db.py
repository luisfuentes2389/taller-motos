import sqlite3
from config import ruta_db

def conectar():
    conn = sqlite3.connect(ruta_db())
    conn.row_factory = sqlite3.Row
    return conn

# --- ESTA FUNCIÓN ES LA QUE FALTA ---
def crear_tabla_servicios():
    conn = sqlite3.connect(ruta_db())
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS servicios (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            moto_id INTEGER NOT NULL,
            fecha TEXT NOT NULL,
            tipo TEXT NOT NULL,
            descripcion TEXT,
            costo REAL NOT NULL,
            estado TEXT NOT NULL,
            FOREIGN KEY (moto_id) REFERENCES motos(id)
        )
    """)

    conn.commit()
    conn.close()

def agregar_columna_fecha_si_no_existe():
    conn = sqlite3.connect(ruta_db())
    cursor = conn.cursor()

    try:
        cursor.execute("ALTER TABLE servicios ADD COLUMN fecha TEXT")
        conn.commit()
    except sqlite3.OperationalError:
       
        pass

    conn.close()



def agregar_servicio(moto_id, fecha, tipo, descripcion, costo, estado):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO servicios
        (moto_id, fecha, tipo, descripcion, costo, estado)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (moto_id, fecha, tipo, descripcion, costo, estado))

    conn.commit()
    conn.close()


# Esta es la que usaremos para mostrar en la tabla con nombres reales
def obtener_servicios_con_moto():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT 
            servicios.id,
            servicios.moto_id,
            servicios.fecha,        
            servicios.tipo,
            servicios.descripcion,
            servicios.costo,
            servicios.estado,
            motos.marca,
            motos.modelo,
            motos.placa,
            clientes.id AS cliente_id,          -- 👈 ESTA LÍNEA ES LA CLAVE
            clientes.nombre AS nombre_cliente
        FROM servicios 
        JOIN motos ON servicios.moto_id = motos.id
        JOIN clientes ON motos.cliente_id = clientes.id           
    """)

    servicios = cursor.fetchall()
    conn.close()
    return servicios

def actualizar_estado_servicio(servicio_id, nuevo_estado):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE servicios
        SET estado = ?
        WHERE id = ?
    """, (nuevo_estado, servicio_id))

    conn.commit()
    conn.close()


# Agregamos esta por si taller_motos.py todavía la pide por su nombre antiguo
def obtener_servicios():
    return obtener_servicios_con_moto()
import sqlite3
from config import ruta_db

def eliminar_servicio(servicio_id):
    conn = sqlite3.connect(ruta_db())
    cursor = conn.cursor()
    cursor.execute("DELETE FROM servicios WHERE id = ?", (servicio_id,))
    conn.commit()
    conn.close()



def obtener_servicios_por_cliente(cliente_id):
        conn = conectar()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT servicios.*, clientes.nombre AS nombre_cliente
            FROM servicios
            JOIN motos ON servicios.moto_id = motos.id
            JOIN clientes ON motos.cliente_id = clientes.id
            WHERE clientes.id = ?
            AND servicios.estado != 'Facturado'
        """, (cliente_id,))

        servicios = cursor.fetchall()
        conn.close()
        return servicios



