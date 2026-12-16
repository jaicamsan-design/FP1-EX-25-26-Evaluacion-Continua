from collections import namedtuple

Producto = namedtuple('Producto', [
    'nombre',       # tipo str
    'categoria',    # tipo str
    'precio',       # tipo float
    'fecha_compra'  # tipo date
])

def categoria_mayor_gasto(productos: list[Producto]) -> tuple[str, float] | None:
    """
    Determina la categoría con el mayor gasto total. Devuelve el nombre de la categoría
    junto con el gasto total en esa categoría.

    Si la lista de productos está vacía, devuelve None.

    Parámetros:
    productos (list[Producto]): Lista de productos.

    Devuelve:
    tuple[str, float] | None: La categoría con el mayor gasto total y el gasto total, o None si la lista de productos está vacía.
    """
    resultado = None
    max_precio = -1

    if len(productos) == 0:
       return None

    lista_categoria_gastos = {}
    for p in productos:
        if p.categoria not in lista_categoria_gastos:
            lista_categoria_gastos[p.categoria] = p.precio

        else:
            lista_categoria_gastos[p.categoria] += p.precio

    for categoria, precio in lista_categoria_gastos.items():
        if resultado == None or precio > max_precio:
            resultado = (categoria, precio)
            max_precio = precio

    return resultado