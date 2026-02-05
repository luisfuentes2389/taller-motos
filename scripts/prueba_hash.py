import sqlite3
from seguridad import verificar_password

conn = sqlite3.connect("taller.db")
cursor = conn.cursor()

cursor.execute("SELECT password FROM usuarios WHERE usuario='admin'")
password_guardado = cursor.fetchone()[0]

print(password_guardado)
print(verificar_password("1234", password_guardado))

conn.close()
