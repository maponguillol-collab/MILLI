# Programa: Búsqueda en una matriz bidimensional

# Definimos una matriz 3x3 con valores numéricos
matriz = [
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
]

def buscar_valor(matriz, valor):
    """
    Busca un valor dentro de una matriz bidimensional.
    Retorna la posición (fila, columna) si lo encuentra,
    o None si no existe en la matriz.
    """
    for i in range(len(matriz)):
        for j in range(len(matriz[i])):
            if matriz[i][j] == valor:
                return i, j  # devuelve posición encontrada
    return None

# Valor a buscar
valor_buscado = 50

# Llamamos a la función
posicion = buscar_valor(matriz, valor_buscado)

# Mostramos el resultado
if posicion:
    print(f"✅ El valor {valor_buscado} se encontró en la posición (fila={posicion[0]}, columna={posicion[1]}).")
else:
    print(f"❌ El valor {valor_buscado} no se encontró en la matriz.")
