# PROBLEMA 3 - FASE 5

def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

inventario = [
    ["A01", "Teclado", 5, 10],
    ["A02", "Mouse", 15, 10],
    ["A03", "Monitor", 3, 8],
    ["A04", "CPU", 7, 7],
    ["A05", "Impresora", 2, 5]
]

print("LISTA DE PEDIDOS\n")

for articulo in inventario:
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)

    print("Artículo:", nombre)
    print("Cantidad a pedir:", cantidad_pedir)
    print("-------------------")

