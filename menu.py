def pinta_menu(rol):
    print(f"\n--- 🏪 SISTEMA DE VENTAS | ROL: {rol.upper()} ---")
    print("1. Ver catálogo")
    
    if rol == "admin":
        print("2. Añadir producto nuevo")
        print("3. Valor total del negocio (Recursivo)")
        print("4. Ver historial de ventas")
    elif rol == "cliente":
        print("2. Comprar algo")
        print("3. Ver mi carrito/compras")
    elif rol == "usuario":
        print("2. Buscar por categoría")
        # El usuario visita no ve ventas
        
    print("5. Salir")
    return input("\n¿Qué quieres hacer?: ")