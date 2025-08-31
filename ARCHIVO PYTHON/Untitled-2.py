# Programa: Ordenar una fila específica de una matriz bidimensional

# Definimos una matriz 3x3 con valores numéricos
matriz = [
    [34, 12, 25],
    [90, 11, 56],
    [45, 78, 23]
]

def bubble_sort(lista):
    """
    Algoritmo Bubble Sort para ordenar una lista en orden ascendente.
    """
    n = len(lista)
    for i in range(n - 1):
        for j in range(n - i - 1):
            if lista[j] > lista[j + 1]:
                # Intercambiamos los valores
                lista[j], lista[j + 1] = lista[j + 1], lista[j]

def ordenar_fila(matriz, fila):
    """
    Ordena una fila específica de la matriz en orden ascendente.
    """
    if fila < 0 or fila >= len(matriz):
        print("⚠️ Error: la fila indicada no existe en la matriz.")
        return
    
    # Aplicamos bubble sort a la fila elegida
    bubble_sort(matriz[fila])

# Mostramos la matriz original
print("📌 Matriz original:")
for fila in matriz:
    print(fila)

# Fila a ordenar (ejemplo: fila 1, que corresponde a la segunda fila)
fila_a_ordenar = 1
ordenar_fila(matriz, fila_a_ordenar)

# Mostramos la matriz con la fila ordenada
print(f"\n📌 Matriz con la fila {fila_a_ordenar} ordenada:")
for fila in matriz:
    print(fila)
