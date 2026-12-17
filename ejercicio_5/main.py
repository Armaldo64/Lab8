"""
Reto: reservas de grupos

DATOS
puestos = [[1, 0, 0], [0, 1, 0]]

IMPLEMENTA
reservar_grupo(puestos, coordenadas): recibe una lista de tuplas (fila, columna).
Supone que cada coordenada es una tupla de dos enteros y que el tablero es
rectangular, no vacio, con estados 0 o 1.
- Si la lista esta vacia, devuelve False.
- Si hay coordenadas repetidas, invalidas, negativas o puestos ocupados,
  devuelve False y NO modifica ninguna celda.
- Solo si todas las coordenadas son validas y disponibles, reserva todos los
  puestos (estado 1) y devuelve True.
Utiliza un set para detectar duplicados. Comprueba todas las condiciones
antes de modificar el tablero. No utilices input().

COMPROBACIONES CON PRINT
Usa una copia NUEVA del tablero inicial para CADA caso:
- [(0, 1), (1, 0)]: True.
- [(0, 1), (0, 1)]: False.
- [(0, 1), (0, 0)]: False.
- [(0, 1), (8, 0)]: False.
- []: False.
Muestra el tablero tras cada llamada. Agrega un caso propio.

ANALISIS EN COMENTARIOS
Por que no debes reservar cada puesto inmediatamente despues de comprobarlo,
antes de revisar el resto del grupo?

COMMIT SUGERIDO
Completa ejercicio 5: reserva de grupos sin cambios parciales
"""

def clonar_tablero(tablero):
    #Crea una copia independiente de una matriz de listas.
    return [fila[:] for fila in tablero]


def reservar_grupo(puestos, coordenadas):
    #Reserva todas las coordenadas si son válidas, únicas y libres; si no, retorna False.
    if not puestos or not coordenadas:
        return False

    if len(set(coordenadas)) != len(coordenadas):
        return False

    cantidad_filas = len(puestos)
    cantidad_columnas = len(puestos[0])

    for fila, columna in coordenadas:
        if not (0 <= fila < cantidad_filas and 0 <= columna < cantidad_columnas):
            return False
        if puestos[fila][columna] == 1:
            return False

    for fila, columna in coordenadas:
        puestos[fila][columna] = 1

    return True


if __name__ == "__main__":
    puestos_iniciales = [[1, 0, 0], [0, 1, 0]]
    casos = [
        [(0, 1), (1, 0)],
        [(0, 1), (0, 1)],
        [(0, 1), (0, 0)],
        [(0, 1), (8, 0)],
        [],
        # Caso propio: dos puestos disponibles distintos en la última columna
        [(0, 2), (1, 2)],
    ]

    print(f"Tablero inicial: {puestos_iniciales}")
    for coords in casos:
        tablero = clonar_tablero(puestos_iniciales)
        resultado = reservar_grupo(tablero, coords)
        print(f"Coordenadas {coords} -> {resultado} | Tablero tras llamada: {tablero}")


# ANALISIS
# - No se debe reservar cada puesto inmediatamente despues de comprobarlo porque
#   si una coordenada posterior falla (por estar ocupada, fuera de rango,
#   negativa o duplicada), la operacion completa debe devolver False sin dejar
#   cambios parciales en el tablero.
# - Si modificaramos sobre la marcha, los primeros puestos del grupo quedarian
#   marcados como ocupados (1) aunque la reserva grupal haya sido rechazada,
#   corrompiendo el estado del tablero y obligando a deshacer cambios manualmente.
