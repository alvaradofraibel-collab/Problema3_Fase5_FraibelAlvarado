# Problema 3 - Auditoría de Inventario
# Estudiante: Fraibel Alvarado

# Matriz con los artículos
# [Código Artículo, Nombre, Stock Actual, Stock Mínimo]

inventario = [
    [1, "Cuadernos", 10, 20],
    [2, "Lapices", 25, 20],
    [3, "Borradores", 5, 15],
    [4, "Colores", 8, 10],
    [5, "Reglas", 12, 12]
]

# Función para calcular la cantidad que se debe pedir
def calcular_pedido(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        pedido = stock_minimo - stock_actual
    else:
        pedido = 0

    return pedido


# Mostrar lista de pedidos
print("LISTA DE PEDIDOS")
print("-----------------------------")

for articulo in inventario:

    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)

    print("Articulo:", nombre)
    print("Stock actual:", stock_actual)
    print("Stock minimo:", stock_minimo)
    print("Cantidad a pedir:", cantidad_pedir)
    print("-----------------------------")