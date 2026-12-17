"""
Reporte de ocupacion

DATOS
puestos = [[1, 0, 1, 0], [0, 0, 1, 0], [1, 1, 1, 0]]

IMPLEMENTA
1. resumir_filas(puestos): devuelve una lista de tuplas
   (numero_de_fila, ocupados, disponibles). Puedes utilizar sum().
2. transformar_estados(puestos, transformar): aplica la funcion recibida a cada
   estado mediante una comprension anidada. Devuelve una tabla nueva sin
   modificar el tablero original.
Llama a transformar_estados con una lambda que transforme 0 en "Disponible"
y 1 en "Ocupado".

COMPROBACIONES CON PRINT
- Resumen esperado: [(0, 2, 2), (1, 1, 3), (2, 3, 1)].
- Muestra la tabla de textos y el tablero original despues de transformarlo.
- Agrega un tablero propio con una unica fila y comprueba sus resultados.

ANALISIS EN COMENTARIOS
- Es correcto decir que una comprension evita recorrer los puestos? Explica.
- Cuantos estados se transforman en el ejemplo inicial?

COMMIT SUGERIDO
Completa ejercicio 4: reportes y transformacion de estados
"""

def resumir_filas(puestos):
    #Devuelve [(numero_de_fila, ocupados, disponibles), ...] para cada fila.
    return [
        (i, sum(fila), len(fila) - sum(fila))
        for i, fila in enumerate(puestos)
    ]


def transformar_estados(puestos, transformar):
    #Devuelve una nueva matriz aplicando transformar a cada estado.
    return [
        [transformar(elemento) for elemento in fila]
        for fila in puestos
    ]


if __name__ == "__main__":
    puestos = [[1, 0, 1, 0], [0, 0, 1, 0], [1, 1, 1, 0]]
    resumen_esperado = [(0, 2, 2), (1, 1, 3), (2, 3, 1)]

    resumen = resumir_filas(puestos)
    print("Resumen por fila (fila, ocupados, disponibles):", resumen)
    print("Coincide con resumen esperado:", resumen == resumen_esperado)

    puestos_transformados = transformar_estados(
        puestos,
        lambda x: "Disponible" if x == 0 else "Ocupado",
    )
    print("Tabla de textos:", puestos_transformados)
    print("Tablero original tras transformar:", puestos)

    # Tablero propio con una unica fila
    tablero_una_fila = [[1, 0, 0, 1, 0]]
    print("\nResumen tablero de 1 fila:", resumir_filas(tablero_una_fila))
    print(
        "Textos tablero de 1 fila:",
        transformar_estados(
            tablero_una_fila,
            lambda x: "Disponible" if x == 0 else "Ocupado",
        ),
    )
    print("Original tablero de 1 fila:", tablero_una_fila)


# ANALISIS
# - No es correcto decir que una comprension evita recorrer los puestos.
#   Una comprension de listas (simple o anidada) sigue recorriendo los elementos;
#   lo que hace es expresar el recorrido y la construccion de la nueva lista de
#   forma mas compacta y declarativa que un bucle for tradicional con .append().
#   En resumir_filas, ademas, se llama a sum(fila) dos veces por fila, lo que
#   recorre cada fila dos veces (o una sola vez si se guarda ocupados = sum(fila)).
# - En el ejemplo inicial (3 filas x 4 columnas = 12 celdas) se transforman
#   12 estados (uno por cada puesto del tablero).