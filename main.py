from modulos.gestion_datos import (
    registrar_prod, mostrar_todo, comprar_item, 
    buscar_por_cat, reporte_admin_ventas, ver_mis_compras, productos
)
from modulos.validaciones import validar_numero, validar_rol, validar_texto
from modulos.funciones_utiles import sumar_totales_recursivo
from modulos.menu import pinta_menu

def inicio():
    print("====================================")
    print("  BIENVENIDO AL GESTOR DE ALKEMY  ")
    print("====================================")
    
    mi_rol = validar_rol()
    
    while True:
        op = pinta_menu(mi_rol)

        if op == "1":
            mostrar_todo()

        elif op == "2":
            if mi_rol == "admin":
                n = validar_texto("Nombre: ")
                p = validar_numero("Precio: ", float)
                s = validar_numero("Stock inicial: ", int)
                c = validar_texto("Categoría: ")
                registrar_prod(n, p, c, s)
            elif mi_rol == "cliente":
                p_nombre = input("¿Qué buscas?: ")
                p_cant = validar_numero("¿Cuántos llevas?: ", int)
                comprar_item(p_nombre, p_cant, id_rol="cliente")
            elif mi_rol == "usuario":
                cat_input = input("Categoría a filtrar: ")
                buscar_por_cat(cat_input)

        elif op == "3":
            if mi_rol == "admin":
                # Uso la recursividad para el total
                precios = [p['precio'] * p['cantidad'] for p in productos]
                total_lucas = sumar_totales_recursivo(precios)
                print(f"\n📊 El valor total del stock es: ${total_lucas:,.2f}")
            elif mi_rol == "cliente":
                ver_mis_compras()

        elif op == "4" and mi_rol == "admin":
            reporte_admin_ventas()

        elif op == "5":
            print("\n¡Nos vemos! Gracias por usar el sistema.")
            break
        else:
            print("\n❌ Opción no válida.")

if __name__ == "__main__":
    inicio()