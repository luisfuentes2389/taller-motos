import tkinter as tk
from tkinter import messagebox
import sqlite3

from taller_motos import TallerMotos
from seguridad import verificar_password, hash_password
from config import ruta_db
from database.init_db import inicializar_bd
from tkinter import PhotoImage
from database.facturas_db import crear_tabla_facturas

crear_tabla_facturas()



inicializar_bd()

# ------------------ FUNCIONES ------------------

def login():
    usuario = entry_usuario.get().strip()
    password = entry_password.get().strip()

    if not usuario or not password:
        messagebox.showwarning("Campos vacíos", "Complete todos los campos")
        return

    conn = sqlite3.connect(ruta_db())
    cursor = conn.cursor()
    cursor.execute(
        "SELECT password FROM usuarios WHERE usuario=?",
        (usuario,)
    )
    resultado = cursor.fetchone()
    conn.close()

    if resultado and verificar_password(password, resultado[0]):
        messagebox.showinfo("Éxito", f"Bienvenido {usuario}")
        root.destroy()

        app = tk.Tk()
        TallerMotos(app)
        app.mainloop()
    else:
        messagebox.showerror("Error", "Usuario o contraseña incorrectos")


def abrir_crear_usuario():
    ventana = tk.Toplevel(root)
    ventana.title("Crear usuario")
    ventana.geometry("300x260")
    ventana.resizable(False, False)

    tk.Label(ventana, text="Nuevo usuario", font=("Arial", 12, "bold")).pack(pady=10)

    tk.Label(ventana, text="Usuario").pack()
    entry_user = tk.Entry(ventana)
    entry_user.pack()

    tk.Label(ventana, text="Contraseña").pack(pady=5)
    entry_pass = tk.Entry(ventana, show="*")
    entry_pass.pack()

    tk.Label(ventana, text="Confirmar contraseña").pack(pady=5)
    entry_pass2 = tk.Entry(ventana, show="*")
    entry_pass2.pack()

    def guardar_usuario():
        user = entry_user.get().strip()
        pwd1 = entry_pass.get().strip()
        pwd2 = entry_pass2.get().strip()

        if not user or not pwd1 or not pwd2:
            messagebox.showwarning("Error", "Complete todos los campos")
            return

        if pwd1 != pwd2:
            messagebox.showerror("Error", "Las contraseñas no coinciden")
            return

        password_hash = hash_password(pwd1)

        try:
            conn = sqlite3.connect(ruta_db())
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO usuarios (usuario, password) VALUES (?, ?)",
                (user, password_hash)
            )
            conn.commit()
            conn.close()
            messagebox.showinfo("Éxito", "Usuario creado correctamente")
            ventana.destroy()
        except sqlite3.IntegrityError:
            messagebox.showerror("Error", "El usuario ya existe")

    tk.Button(
        ventana,
        text="Guardar usuario",
        bg="#4CAF50",
        fg="white",
        width=20,
        command=guardar_usuario
    ).pack(pady=15)


# ------------------ INTERFAZ ------------------

root = tk.Tk()
root.title("Login - Taller de Motos")
root.geometry("360x480")
root.resizable(False, False)

logo = tk.PhotoImage(file="moto_mono.png")
logo = logo.subsample(4,4)
label_logo = tk.Label(root, image=logo)
label_logo.pack(pady=10)

tk.Label(root, text="TALLER DE MOTOS", font=("Arial", 16, "bold")).pack(pady=15)

tk.Label(root, text="Usuario").pack()
entry_usuario = tk.Entry(root, width=30)
entry_usuario.pack()

tk.Label(root, text="Contraseña").pack(pady=5)
entry_password = tk.Entry(root, width=30, show="*")
entry_password.pack()

tk.Button(
    root,
    text="Ingresar",
    width=25,
    bg="#2196F3",
    fg="white",
    command=login
).pack(pady=15)

tk.Button(
    root,
    text="Crear usuario",
    width=25,
    command=abrir_crear_usuario
).pack()

root.mainloop()
