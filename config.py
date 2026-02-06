import os
import sys

def ruta_base():
    if getattr(sys, 'frozen', False):
        return os.path.dirname(sys.executable)
    return os.path.dirname(os.path.abspath(__file__))

def carpeta_datos():
    ruta = os.path.join(os.path.expanduser("~"), "Documents", "TallerMotos")
    os.makedirs(ruta, exist_ok=True)
    return ruta

def ruta_db():
    return os.path.join(carpeta_datos(), "taller.db")
