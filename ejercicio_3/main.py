"""
Reservar y liberar puestos

DATOS
puestos = [[1, 0, 1], [0, 0, 1]]

IMPLEMENTA
1. reservar_puesto(puestos, coordenada): si la coordenada es valida y el puesto
   esta disponible, cambia su estado a 1 y devuelve True. En otro caso, False.
2. liberar_puesto(puestos, coordenada): si la coordenada es valida y el puesto
   esta ocupado, cambia su estado a 0 y devuelve True. En otro caso, False.
Rechaza indices negativos y coordenadas fuera del tablero.
Supone que coordenada es una tupla de dos enteros y el tablero es rectangular,
no vacio y contiene solo 0 y 1. Estas funciones SI modifican el tablero.

COMPROBACIONES CON PRINT
Realiza en orden, sobre el mismo tablero:
- Reservar (0, 1): True.
- Reservar otra vez (0, 1): False.
- Liberar (1, 2): True.
- Liberar otra vez (1, 2): False.
- Reservar (5, 0): False.
- Reservar (-1, 0): False.
Muestra el tablero final y agrega una comprobacion propia.

ANALISIS EN COMENTARIOS
Es necesario recorrer todo el tablero para reservar una coordenada conocida?
Justifica la complejidad de reservar, sin contar la impresion del tablero.

COMMIT SUGERIDO
Completa ejercicio 3: reservas y liberaciones
"""

def reservar_puesto(puestos, coordenada):
    """Reserva el puesto en coordenada si es válida y está disponible (0 -> 1)."""
    fila, columna = coordenada
    cantidad_filas = len(puestos)
    cantidad_columnas = len(puestos[0])

    if 0 <= fila < cantidad_filas and 0 <= columna < cantidad_columnas:
        if puestos[fila][columna] == 0:
            puestos[fila][columna] = 1
            return True

    return False


def liberar_puesto(puestos, coordenada):
    """Libera el puesto en coordenada si es válida y está ocupado (1 -> 0)."""
    fila, columna = coordenada
    cantidad_filas = len(puestos)
    cantidad_columnas = len(puestos[0])

    if 0 <= fila < cantidad_filas and 0 <= columna < cantidad_columnas:
        if puestos[fila][columna] == 1:
            puestos[fila][columna] = 0
            return True

    return False


if __name__ == "__main__":
    puestos = [[1, 0, 1], [0, 0, 1]]

    print(f"Puestos iniciales: {puestos}")
    print(f"Reservar (0, 1): {reservar_puesto(puestos, (0, 1))}")
    print(f"Reservar otra vez (0, 1): {reservar_puesto(puestos, (0, 1))}")
    print(f"Liberar (1, 2): {liberar_puesto(puestos, (1, 2))}")
    print(f"Liberar otra vez (1, 2): {liberar_puesto(puestos, (1, 2))}")
    print(f"Reservar (5, 0): {reservar_puesto(puestos, (5, 0))}")
    print(f"Reservar (-1, 0): {reservar_puesto(puestos, (-1, 0))}")

    # Comprobacion propia: reservar un puesto disponible en la segunda fila, (1, 1)
    print(f"Reservar (1, 1): {reservar_puesto(puestos, (1, 1))}")

    print(f"Puestos finales: {puestos}")


# ANALISIS
# - No es necesario recorrer todo el tablero para reservar una coordenada conocida.
#   Como conocemos directamente los indices (fila, columna) y el tablero es una lista
#   de listas, accedemos de forma directa a puestos[fila][columna] tras comprobar
#   los limites.
# - La complejidad temporal de reservar_puesto es O(1) (tiempo constante):
#   calcular len(puestos) y len(puestos[0]) en listas de Python es O(1), las
#   comparaciones de limites son O(1) y la indexacion/asignacion directa en
#   puestos[fila][columna] tambien es O(1), independientemente del tamano del tablero.
# - La complejidad espacial adicional es O(1) (espacio constante), ya que solo se
#   usan unas pocas variables escalares y la modificacion se hace in-place.
