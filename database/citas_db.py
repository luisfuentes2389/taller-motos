
import sqlite3
from config import ruta_db

def crear_tabla_citas():
    conn = sqlite3.connect(ruta_db())
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS citas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            cliente_id INTEGER NOT NULL,
            moto_id INTEGER NOT NULL,
            fecha TEXT NOT NULL,
            hora TEXT NOT NULL,
            motivo TEXT NOT NULL,
            estado TEXT NOT NULL,
            FOREIGN KEY (cliente_id) REFERENCES clientes(id),
            FOREIGN KEY (moto_id) REFERENCES motos(id)
        )
    """)

    conn.commit()
    conn.close()


def agregar_cita(cliente_id, moto_id, fecha, hora, motivo):
    conn = sqlite3.connect(ruta_db())
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO citas (cliente_id, moto_id, fecha, hora, motivo, estado)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (cliente_id, moto_id, fecha, hora, motivo, "Programada"))

    conn.commit()
    conn.close()


def obtener_citas():
    conn = sqlite3.connect(ruta_db())
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()

    cursor.execute("""
        SELECT citas.id, citas.fecha, citas.hora, citas.motivo, citas.estado,
               clientes.nombre AS cliente,
               motos.marca, motos.modelo
        FROM citas
        JOIN clientes ON citas.cliente_id = clientes.id
        JOIN motos ON citas.moto_id = motos.id
    """)

    datos = cursor.fetchall()
    conn.close()
    return datos


def cancelar_cita(cita_id):
    conn = sqlite3.connect(ruta_db())
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE citas
        SET estado = ?
        WHERE id = ?
    """, ("Cancelada", cita_id))

    conn.commit()
    conn.close()

def agregar_columna_moto_si_no_existe():
    conn = sqlite3.connect(ruta_db())
    cursor = conn.cursor()

    try:
        cursor.execute("ALTER TABLE citas ADD COLUMN moto_id INTEGER")
    except sqlite3.OperationalError:
        pass  # Ya existe

    conn.commit()
    conn.close()

def eliminar_cita(id_cita):
    conn = sqlite3.connect(ruta_db())
    cursor = conn.cursor()
    cursor.execute("DELETE FROM citas WHERE id = ?", (id_cita,))
    conn.commit()
    conn.close()




