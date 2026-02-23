import tkinter as tk
from tkinter import messagebox
import sqlite3
import ttkbootstrap as ttk
from ttkbootstrap.constants import *

from taller_motos import TallerMotos
from seguridad import verificar_password, hash_password
from config import ruta_db
from database.init_db import inicializar_bd

inicializar_bd()

# ─── Ventana raíz única — nunca se destruye, solo se oculta ───
root = ttk.Window(themename="cyborg")
root.title("Login - Taller de Motos")
root.geometry("500x650")
root.resizable(True, True)


# ------------------ FUNCIONES ------------------

def login():
    usuario  = entry_usuario.get().strip()
    password = entry_password.get().strip()

    if not usuario or not password:
        messagebox.showwarning("Campos vacíos", "Complete todos los campos")
        return

    conn = sqlite3.connect(ruta_db())
    cursor = conn.cursor()
    cursor.execute("SELECT password FROM usuarios WHERE usuario=?", (usuario,))
    resultado = cursor.fetchone()
    conn.close()

    if resultado and verificar_password(password, resultado[0]):
        # Ocultar login y abrir el sistema en una Toplevel (misma raíz, sin destruir)
        root.withdraw()
        ventana_app = ttk.Toplevel(root)
        ventana_app.title("Sistema de Gestión - Taller de Motos")
        ventana_app.geometry("1280x750")
        ventana_app.protocol("WM_DELETE_WINDOW", root.quit)
        TallerMotos(ventana_app)
    else:
        messagebox.showerror("Error", "Usuario o contraseña incorrectos")


def abrir_crear_usuario():
    ventana = ttk.Toplevel(root)
    ventana.title("Crear usuario")
    ventana.geometry("340x300")
    ventana.resizable(False, False)

    ttk.Label(ventana, text="Nuevo Usuario",
              font=("Arial", 13, "bold"), bootstyle="info").pack(pady=15)

    frame = ttk.Frame(ventana)
    frame.pack(fill='both', expand=True, padx=20)

    ttk.Label(frame, text="Usuario:").grid(row=0, column=0, sticky='w', pady=6)
    entry_user = ttk.Entry(frame, width=28)
    entry_user.grid(row=0, column=1, pady=6, padx=8)

    ttk.Label(frame, text="Contraseña:").grid(row=1, column=0, sticky='w', pady=6)
    entry_pass = ttk.Entry(frame, width=28, show="*")
    entry_pass.grid(row=1, column=1, pady=6, padx=8)

    ttk.Label(frame, text="Confirmar:").grid(row=2, column=0, sticky='w', pady=6)
    entry_pass2 = ttk.Entry(frame, width=28, show="*")
    entry_pass2.grid(row=2, column=1, pady=6, padx=8)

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
        try:
            conn = sqlite3.connect(ruta_db())
            cursor = conn.cursor()
            cursor.execute("INSERT INTO usuarios (usuario, password) VALUES (?, ?)",
                           (user, hash_password(pwd1)))
            conn.commit()
            conn.close()
            messagebox.showinfo("Éxito", "Usuario creado correctamente")
            ventana.destroy()
        except sqlite3.IntegrityError:
            messagebox.showerror("Error", "El usuario ya existe")

    ttk.Button(frame, text="Guardar Usuario", bootstyle="success",
               command=guardar_usuario, width=22).grid(row=3, column=0, columnspan=2, pady=18)


# ------------------ INTERFAZ LOGIN ------------------

try:
    logo = tk.PhotoImage(file="moto_mono.png").subsample(4, 4)
    ttk.Label(root, image=logo).pack(pady=10)
    root._logo = logo
except Exception:
    ttk.Label(root, text="🏍", font=("Arial", 48)).pack(pady=10)

ttk.Label(root, text="TALLER DE MOTOS",
          font=("Arial", 18, "bold"), bootstyle="info").pack(pady=5)
ttk.Label(root, text="Sistema de Gestión",
          font=("Arial", 10), bootstyle="secondary").pack(pady=2)

ttk.Separator(root).pack(fill='x', padx=30, pady=15)

frame_form = ttk.Frame(root)
frame_form.pack(fill='x', padx=30)

ttk.Label(frame_form, text="Usuario", font=("Arial", 10)).pack(anchor='w')
entry_usuario = ttk.Entry(frame_form, font=("Arial", 11))
entry_usuario.pack(fill='x', pady=(2, 12))

ttk.Label(frame_form, text="Contraseña", font=("Arial", 10)).pack(anchor='w')
entry_password = ttk.Entry(frame_form, font=("Arial", 11), show="*")
entry_password.pack(fill='x', pady=(2, 20))
entry_password.bind("<Return>", lambda e: login())

ttk.Button(frame_form, text="Ingresar", bootstyle="info",
           command=login, width=28).pack(pady=4)
ttk.Button(frame_form, text="Crear usuario", bootstyle="outline-secondary",
           command=abrir_crear_usuario, width=28).pack(pady=4)

ttk.Separator(root).pack(fill='x', padx=30, pady=15)
ttk.Label(root, text="© 2025 Taller de Motos",
          font=("Arial", 8), bootstyle="secondary").pack()

root.mainloop()
