import sqlite3

DB = "taller.db"

def agregar_moto(cliente_id, marca, modelo, placa, anio, color):
    conn = sqlite3.connect(DB)
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO motos (cliente_id, marca, modelo, placa, anio, color)
    VALUES (?, ?, ?, ?, ?, ?)
    """, (cliente_id, marca, modelo, placa, anio, color))

    conn.commit()
    conn.close()

def obtener_motos_por_cliente(cliente_id):
    conn = sqlite3.connect(DB)
    cursor = conn.cursor()

    cursor.execute("""
    SELECT id, marca, modelo, placa
    FROM motos
    WHERE cliente_id = ?
    """, (cliente_id,))

    motos = cursor.fetchall()
    conn.close()
    return motos
