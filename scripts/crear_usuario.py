import sqlite3
from seguridad import encriptar_password


conn = sqlite3.connect("taller.db")
cursor = conn.cursor()

usuario = "admin"
password = encriptar_password("1234")

cursor.execute("""
UPDATE usuarios
SET password = ?
WHERE usuario = ?
""", (password, usuario))

conn.commit()
conn.close()

print("Contraseña del usuario admin actualizada y encriptada")
