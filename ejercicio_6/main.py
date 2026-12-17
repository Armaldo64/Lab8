"""
Reto: varios laboratorios

DATOS
laboratorios = {
    "A": [[1, 0, 0], [0, 1, 0]],
    "B": [[1, 1], [1, 1]],
    "C": [[0, 0, 0]]
}

IMPLEMENTA
1. resumir_laboratorios(laboratorios): devuelve un diccionario con cada nombre
   como clave y una tupla (total_de_puestos, ocupados, disponibles) como valor.
2. laboratorios_con_cupo(resumen, cantidad): devuelve un set con los nombres
   de los laboratorios con al menos cantidad puestos disponibles.
   Si cantidad <= 0, devuelve un set vacio.
No modifiques los datos recibidos. Puedes utilizar sum().

COMPROBACIONES CON PRINT
- Resumen esperado: {"A": (6, 2, 4), "B": (4, 4, 0), "C": (3, 0, 3)}.
- Para cantidad 3: {"A", "C"}.
- Para cantidad 4: {"A"}.
- Para cantidad 5: set vacio.
- Comprueba tambien cantidad 0.
- Agrega un laboratorio propio y repite las consultas.
El orden de los elementos de un set no importa.

ANALISIS EN COMENTARIOS
Usa P para el total de puestos y L para el numero de laboratorios.
Que elementos revisa cada funcion? Justifica sus complejidades por separado.

COMMIT SUGERIDO
Completa ejercicio 6: resumen de multiples laboratorios
"""

def resumir_laboratorios(laboratorios):
    """Devuelve {nombre: (total_de_puestos, ocupados, disponibles)} sin modificar entrada."""
    resumen = {}
    for laboratorio, filas in laboratorios.items():
        total = 0
        ocupados = 0
        for fila in filas:
            total += len(fila)
            ocupados += sum(fila)
        resumen[laboratorio] = (total, ocupados, total - ocupados)
    return resumen


def laboratorios_con_cupo(resumen, cantidad):
    """Devuelve un set con laboratorios que tengan al menos cantidad disponibles."""
    if cantidad <= 0:
        return set()

    return {
        laboratorio
        for laboratorio, (_, _, disponibles) in resumen.items()
        if disponibles >= cantidad
    }


def mostrar_consultas(resumen, cantidades):
    """Imprime los resultados de laboratorios_con_cupo para varias cantidades."""
    for cant in cantidades:
        print(f"Cupo >= {cant}: {laboratorios_con_cupo(resumen, cant)}")


if __name__ == "__main__":
    laboratorios = {
        "A": [[1, 0, 0], [0, 1, 0]],
        "B": [[1, 1], [1, 1]],
        "C": [[0, 0, 0]],
    }

    resumen = resumir_laboratorios(laboratorios)
    print("Resumen inicial:", resumen)
    print("Coincide con resumen esperado:", resumen == {"A": (6, 2, 4), "B": (4, 4, 0), "C": (3, 0, 3)})
    mostrar_consultas(resumen, [3, 4, 5, 0])

    # Laboratorio propio y repeticion de consultas
    laboratorios_ampliados = {
        **laboratorios,
        "D": [[0, 1, 0, 0], [0, 0, 1, 0]],
    }
    resumen_ampliado = resumir_laboratorios(laboratorios_ampliados)
    print("\nResumen con laboratorio D:", resumen_ampliado)
    mostrar_consultas(resumen_ampliado, [3, 4, 5, 6, 0])


# ANALISIS
# - resumir_laboratorios(laboratorios):
#   Revisa cada uno de los L laboratorios y, dentro de cada uno, cada fila y
#   cada uno de los P puestos totales (len(fila) y sum(fila) recorren los
#   puestos de cada fila).
#   Complejidad temporal: O(L + P), o bien O(P) ya que en un tablero no vacio
#   cada puesto pertenece a un laboratorio (en general, visitar L entradas y P
#   celdas toma tiempo lineal en P + L).
#   Complejidad espacial adicional: O(L) para construir el diccionario resumen
#   con una tupla por cada uno de los L laboratorios.
#
# - laboratorios_con_cupo(resumen, cantidad):
#   Si cantidad <= 0, no revisa entradas y retorna set() de inmediato: O(1).
#   Si cantidad > 0, revisa unicamente las L entradas del diccionario resumen
#   (la tupla de cada laboratorio ya precalculada), sin volver a recorrer los
#   P puestos individuales.
#   Complejidad temporal: O(L) (y O(1) cuando cantidad <= 0).
#   Complejidad espacial adicional: O(L) en el peor caso para el set resultante. 
