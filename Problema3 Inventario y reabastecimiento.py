# Problema 3: Inventario y reabastecimiento

CANTIDAD_SIN_PEDIDO = 0


def calcular_cantidad_pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = CANTIDAD_SIN_PEDIDO
    return cantidad


def mostrar_reabastecimiento(inventario):
    print("LISTA DE REABASTECIMIENTO DE INVENTARIO")
    print("-" * 42)
    for articulo in inventario:
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad_a_pedir = calcular_cantidad_pedir(stock_actual, stock_minimo)
        print(f"Articulo: {nombre} | Cantidad a pedir: {cantidad_a_pedir}")


# Matriz con al menos 5 articulos
inventario = [
    ["INV-01", "Teclado USB", 4, 10],
    ["INV-02", "Mouse inalambrico", 15, 10],
    ["INV-03", "Monitor 24 pulgadas", 6, 6],
    ["INV-04", "Cable HDMI", 1, 8],
    ["INV-05", "Memoria USB 32GB", 0, 5]
]

# Ejecucion del programa
mostrar_reabastecimiento(inventario)