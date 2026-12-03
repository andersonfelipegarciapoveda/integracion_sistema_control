
TEMPERATURAS_CALDERA = [
    110.5, 112.3, 115.8, 111.2, 118.4
] * 2000


def filtrar_ruido_termico():
    """Calcula el promedio acumulado de las temperaturas."""

    temperaturas_filtradas = []
    suma_acumulada = 0

    for indice, temperatura in enumerate(TEMPERATURAS_CALDERA):
        suma_acumulada += temperatura

        promedio = suma_acumulada / (indice + 1)
        temperaturas_filtradas.append(promedio)

    return temperaturas_filtradas


def mostrar_resultados():
    """Presenta los resultados del procesamiento térmico."""

    resultado = filtrar_ruido_termico()

    print("Cantidad de lecturas:", len(TEMPERATURAS_CALDERA))
    print("Cantidad de resultados:", len(resultado))
    print("Último promedio:", resultado[-1])

    return resultado
