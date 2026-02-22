import sqlite3
from config import ruta_db
from seguridad import hash_password

def inicializar_bd():
    conn = sqlite3.connect(ruta_db())
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS usuarios (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        usuario TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL,
        rol TEXT DEFAULT 'admin'
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS clientes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        telefono TEXT,
        email TEXT,
        direccion TEXT
    )
    """)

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
    
    cursor.execute("""
CREATE TABLE IF NOT EXISTS servicios (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    moto_id INTEGER NOT NULL,
    tipo TEXT NOT NULL,
    descripcion TEXT,
    costo REAL NOT NULL,
    estado TEXT DEFAULT 'Pendiente',
    FOREIGN KEY (moto_id) REFERENCES motos(id)
)
""")

    
    


    # Crear usuario admin si no existe
    cursor.execute("SELECT COUNT(*) FROM usuarios")
    existe = cursor.fetchone()[0]

    if existe == 0:
        cursor.execute("""
        INSERT INTO usuarios (usuario, password, rol)
        VALUES (?, ?, ?)
        """, (
            "admin",
            hash_password("admin"),
            "admin"
        ))

    

    conn.commit()
    conn.close()
