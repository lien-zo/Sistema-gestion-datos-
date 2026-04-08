# modulos/validaciones.py
from modulos.datos_basicos import ROLES_SISTEMA

def validar_numero(msj, tipo=float):
    """Para que no nos metan letras o números negativos"""
    while True:
        try:
            valor = tipo(input(msj))
            if valor < 0:
                print("❌ No puede ser negativo, pon un número real.")
                continue
            return valor
        except ValueError:
            print(f"❌ Error: Eso no parece un {tipo.__name__}. Reintenta.")

def validar_texto(msj):
    """Mínimo 2 letras para que el nombre tenga sentido"""
    while True:
        t = input(msj).strip()
        if len(t) >= 2:
            return t
        print("❌ Muy corto. Escribe al menos 2 caracteres.")

def validar_rol():
    """Chequeo de quién entra al sistema"""
    while True:
        print(f"Permisos: {ROLES_SISTEMA}")
        r = input("¿Cuál es tu rol?: ").lower().strip()
        if r in ROLES_SISTEMA:
            return r
        print(f"❌ '{r}' no existe. Prueba con uno de la lista.")