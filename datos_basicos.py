# modulos/datos_basicos.py

# Roles fijos (Tupla para que no se muevan)
ROLES_SISTEMA = ("admin", "cliente", "usuario")

# Inventario con el que arranca el negocio
PRODUCTOS_BASE = [
    {"nombre": "Bebida Cola 1.5L", "precio": 1500.0, "categoria": "Bebidas", "cantidad": 50},
    {"nombre": "Agua Mineral", "precio": 800.0, "categoria": "Bebidas", "cantidad": 100},
    {"nombre": "Celular Gama Alta", "precio": 850000.0, "categoria": "Tecnología", "cantidad": 10},
    {"nombre": "Audífonos BT", "precio": 45000.0, "categoria": "Tecnología", "cantidad": 25},
    {"nombre": "Laptop Pro", "precio": 650000.0, "categoria": "Computación", "cantidad": 5},
    {"nombre": "Mouse Gamer", "precio": 12000.0, "categoria": "Computación", "cantidad": 20},
    {"nombre": "Café 1kg", "precio": 18000.0, "categoria": "Alimentos", "cantidad": 15}
]