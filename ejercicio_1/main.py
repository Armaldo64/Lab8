"""
Mapa de puestos

DATOS
puestos = [[1, 0, 1], [0, 0, 1]]
0: disponible. 1: ocupado. Las coordenadas son tuplas (fila, columna), desde cero.

IMPLEMENTA
1. crear_mapa(puestos): devuelve un diccionario {(fila, columna): estado}.
   Utiliza una comprension de diccionarios.
2. obtener_disponibles(puestos): devuelve un set de coordenadas disponibles.
   Utiliza una comprension de conjuntos.
No modifiques el tablero.

COMPROBACIONES CON PRINT
- Muestra el mapa completo y los disponibles.
- Consulta el estado de (1, 2) en el mapa: debe ser 1.
- Disponibles esperados: {(0, 1), (1, 0), (1, 1)}. El orden no importa.
- Agrega y comprueba otro tablero propio.

ANALISIS EN COMENTARIOS
- Cuantas celdas se revisan al obtener los disponibles en el ejemplo?
- Cuantas se revisan para f filas y c columnas? Y para n filas y n columnas?

COMMIT SUGERIDO
Completa ejercicio 1: mapa y puestos disponibles
"""

def crear_mapa(puestos):
    return {
        (fila, columna): estado
        for fila, fila_elementos in enumerate(puestos)
        for columna, estado in enumerate(fila_elementos)
    }


def obtener_disponibles(puestos):
    return {
        (fila, columna)
        for fila, fila_elementos in enumerate(puestos)
        for columna, estado in enumerate(fila_elementos)
        if estado == 0
    }


if __name__ == "__main__":
    puestos = [[1, 0, 1], [0, 0, 1]]
    disponibles_esperados = {(0, 1), (1, 0), (1, 1)}

    mapa = crear_mapa(puestos)
    disponibles = obtener_disponibles(puestos)

    print("Mapa completo:", mapa)
    print("Puestos disponibles:", disponibles)
    print("Disponibles coinciden con los esperados:", disponibles == disponibles_esperados)
    print("Estado en (1, 2):", mapa[(1, 2)])

    # Tablero propio adicional
    tablero_propio = [
        [0, 1, 0, 0],
        [1, 1, 0, 1],
        [0, 0, 1, 0],
    ]
    mapa_propio = crear_mapa(tablero_propio)
    disponibles_propio = obtener_disponibles(tablero_propio)

    print("\nMapa propio:", mapa_propio)
    print("Disponibles en tablero propio:", disponibles_propio)
    print("Estado en (1, 2) en tablero propio:", mapa_propio[(1, 2)])
    
    
# ANALISIS
# En el ejemplo (2 filas x 3 columnas) se revisan 6 celdas (2 * 3 = 6), ya que la comprension recorre todas las posiciones y luego filtra estado == 0.
# Para un tablero de f filas y c columnas se revisan f * c celdas (O(f * c)).
# Para un tablero cuadrado de n filas y n columnas se revisan n * n = n**2 celdas (O(n**2)).