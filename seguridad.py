# import hashlib

# def encriptar_password(password):
#     """
#     Recibe una contraseña en texto plano
#     y devuelve su hash SHA-256
#     """
#     return hashlib.sha256(password.encode()).hexdigest()

# def verificar_password(password_ingresado, password_guardado):
#     """
#     Compara una contraseña ingresada
#     con la contraseña encriptada guardada en la BD
#     """
#     return encriptar_password(password_ingresado) == password_guardado
import hashlib

def hash_password(password):
    """
    Recibe una contraseña en texto plano
    y devuelve su hash SHA-256
    """
    return hashlib.sha256(password.encode('utf-8')).hexdigest()

def verificar_password(password_ingresado, password_guardado):
    """
    Compara una contraseña ingresada
    con la contraseña encriptada guardada en la BD
    """
    return hash_password(password_ingresado) == password_guardado
