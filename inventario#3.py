
inventario = [
    ["ART01", "Disco Duro", 3, 10],
    ["ART02", "Bateria", 1, 10],
    ["ART03", "Monitor", 2, 5],
    ["ART04", "Patch Cord", 20, 15],
    ["ART05", "Audifonos", 1, 8]
]


def calcular_pedido(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        pedido = stock_minimo - stock_actual
    else:
        pedido = 0

    return pedido


print(" REPORTE DE PEDIDOS ")

for articulo in inventario:

    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)

    print("Articulo:", nombre)
    print("Cantidad que se debe pedir:", cantidad_pedir)
    print("----------------------")
