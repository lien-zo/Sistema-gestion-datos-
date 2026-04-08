from modulos.funciones_utiles import calcular_iva, aplicar_descuento
from modulos.datos_basicos import PRODUCTOS_BASE

# Mi lista de productos principal
productos = list(PRODUCTOS_BASE)
ventas_log = [] # Historial de ventas para el reporte

# Uso un set para que no se repitan nombres (evita errores de dedo)
nombres_vistos = {p['nombre'].lower() for p in productos}

def registrar_prod(nombre, precio, cat, stock):
    # Paso a minúsculas para comparar parejo
    nom_limpio = nombre.strip().lower()
    
    if nom_limpio in nombres_vistos:
        print(f"\n❌ Ojo: El producto '{nombre}' ya está en la lista.")
        return False
    
    item = {"nombre": nombre, "precio": precio, "categoria": cat, "cantidad": stock}
    productos.append(item)
    nombres_vistos.add(nom_limpio)
    print(f"\n✅ Listo, '{nombre}' guardado.")
    return True

def comprar_item(nom_prod, cant, id_rol="Generico"):
    for p in productos:
        if p['nombre'].lower() == nom_prod.lower():
            if p['cantidad'] >= cant:
                p['cantidad'] -= cant
                
                # Cálculo de la cuenta
                sub = p['precio'] * cant
                neto = aplicar_descuento(sub, cant)
                total_final = neto + calcular_iva(neto)
                
                # Registro la venta
                ventas_log.append({
                    "quien": id_rol,
                    "prod": p['nombre'],
                    "unidades": cant,
                    "monto": total_final
                })
                
                print(f"\n🛍️ ¡Compra exitosa! Total a pagar: ${total_final:,.2f}")
                return True
    print("\n❌ No se pudo: o no hay stock o escribiste mal el nombre.")

def ver_mis_compras():
    # El cliente solo ve sus transacciones de la sesión
    print("\n" + " MIS COMPRAS ".center(30, "-"))
    mias = [v for v in ventas_log if v['quien'] == "cliente"]
    if not mias:
        print("No has comprado nada todavía.")
    else:
        for m in mias:
            print(f"- {m['prod']} (x{m['unidades']}) | ${m['monto']:,.2f}")

def reporte_admin_ventas():
    # Solo el admin ve todo el movimiento
    print("\n" + " REPORTE DE VENTAS ".center(35, "="))
    if not ventas_log:
        print("Cero ventas registradas.")
    else:
        for n, v in enumerate(ventas_log, 1):
            print(f"{n}. {v['quien'].upper()} compró {v['prod']} por ${v['monto']:,.2f}")

def buscar_por_cat(c):
    print(f"\nResultados para categoría: {c}")
    lista = [p for p in productos if p['categoria'].lower() == c.lower()]
    if lista:
        for p in lista:
            print(f" > {p['nombre']} (Quedan: {p['cantidad']})")
    else:
        print("No pillamos nada en esa categoría.")

def mostrar_todo():
    print("\n" + " STOCK ACTUAL ".center(40, "="))
    print(f"{'PRODUCTO':<20} | {'STOCK':<8} | {'PRECIO':<10}")
    print("-" * 40)
    for p in productos:
        print(f"{p['nombre']:<20} | {p['cantidad']:<8} | ${p['precio']:>9.2f}")