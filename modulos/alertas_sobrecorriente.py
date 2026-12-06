"""Alertas por sobrecorriente en una subestación eléctrica.

Aporte de Lina Marcela Usma López (Tarea 4, Escenario 1): versión
optimizada y normalizada bajo PEP 8 del script de la guía.
"""

# Límite físico del relevador (no se modifica en la refactorización).
LIMITE_SOBRECORRIENTE_A = 25.0

# Mismas lecturas del script original, cargadas una sola vez en un
# conjunto (tabla hash): la pertenencia se consulta en O(1).
HISTORIAL_LECTURAS = frozenset([1.5, 2.0, 12.8, 4.5, 30.2, 1.1] * 5000)


def buscar_valor_critico(valor):
    """Indica si 'valor' (A) existe en el historial y alerta si es crítico.

    Conserva la lógica del script original: la alerta se emite solo
    cuando la lectura existe en el historial y supera el límite.
    """

    existe = valor in HISTORIAL_LECTURAS

    if existe and valor > LIMITE_SOBRECORRIENTE_A:
        limite = LIMITE_SOBRECORRIENTE_A
        print(f"ALERTA: sobrecorriente de {valor} A (límite {limite} A)")

    return existe


def ejecutar_escenario_sobrecorriente():
    """Procesa un paquete de lecturas de prueba del transductor."""

    for lectura in [1.5, 12.8, 30.2]:
        print(f"Lectura {lectura} A")
        buscar_valor_critico(lectura)
