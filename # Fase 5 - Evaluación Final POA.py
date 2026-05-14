# Fase 5 - Evaluación Final POA
# Problema 3: Control de inventario
# Estudiante: Jonny López

# Lista de artículos: código, nombre, stock actual y stock mínimo
inventario = [
    ["A001", "Mouse", 4, 10],
    ["A002", "Teclado", 8, 8],
    ["A003", "Monitor", 2, 5],
    ["A004", "Memoria USB", 15, 12],
    ["A005", "Cable HDMI", 3, 10]
]

# Esta función revisa si hace falta pedir más unidades
def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0

    return cantidad


print("REPORTE DE INVENTARIO")
print("---------------------")

# Se revisa cada artículo de la lista
for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_a_pedir = calcular_cantidad_a_pedir(stock_actual, stock_minimo)

    print()
    print("Código:", codigo)
    print("Artículo:", nombre)
    print("Stock actual:", stock_actual)
    print("Stock mínimo requerido:", stock_minimo)
    print("Cantidad a pedir:", cantidad_a_pedir)

print()
print("Fin del reporte.")