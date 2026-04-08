# modulos/funciones_utiles.py

def calcular_iva(monto, tasa=0.19):
    return monto * tasa

def aplicar_descuento(monto, cantidad):
    # Si llevan más de 10, les hacemos una atención del 10%
    if cantidad > 10:
        return monto * 0.90
    return monto

def sumar_totales_recursivo(lista):
    """
    Suma de montos usando recursividad (Requisito de la clase).
    Si la lista llega vacía, paramos en 0.
    """
    if not lista:
        return 0
    return lista[0] + sumar_totales_recursivo(lista[1:])