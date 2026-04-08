# Mi Proyecto de Gestión de Productos - Módulo 3

Este es el sistema que armé para el proyecto final. La idea es controlar un stock de productos y que diferentes tipos de usuarios puedan interactuar según sus permisos.

## ¿Qué usé para armarlo?
- **Listas y Diccionarios:** Para guardar los productos y el historial de lo que se va vendiendo.
- **Sets:** Los usé en el registro para que no me dupliquen nombres de productos si alguien escribe algo que ya existe.
- **Recursividad:** La apliqué en el reporte del Admin para sumar todos los valores del stock de una forma distinta a un simple bucle.
- **Módulos:** Separé todo en archivos dentro de la carpeta `/modulos` para que el `main.py` no quedara tan gigante y fuera más fácil de leer.

## Los Roles:
- **Admin:** Puede ver cuánto dinero hay en stock, añadir cosas nuevas y ver quién ha comprado.
- **Cliente:** Puede ver el catálogo, comprar (con descuento si lleva más de 10) y ver su propio historial.
- **Usuario:** Solo puede ver productos y filtrar por categoría (tipo visita).

## Desafíos:
Lo más difícil fue conectar las importaciones entre carpetas y lograr que el historial de ventas separara bien qué era del cliente y qué era del reporte general del administrador, pero por otro lado tambien me resultó intuitivo hasta cierto punto,como que obviamente el cliente no debería poder ver toda la información,al cliente le interesa comprar y ver sus propias compras, y el usuario general no debería poder comprar sin registro.