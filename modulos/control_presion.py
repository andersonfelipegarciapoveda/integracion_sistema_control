def verificar_presion(presion_psi):
    """Verifica si la presión alcanza un nivel crítico."""
    print("Analizando transductor de presión...")

    if presion_psi >= 45.0:
        print("Estado crítico: Presión alta detectada en el lazo.")
    else:
        print("Presión dentro del rango de supervisión.")


def ejecutar_escenario_presion():
    """Ejecuta una simulación lógica de presión."""
    presion = 1.5

    for numero_lectura in range(10):
        print(f"\nLectura {numero_lectura + 1}: {presion:.2f} PSI")

        if presion >= 6.0:
            print("CRÍTICO: Umbral alcanzado. Detener simulación.")
            break

        elif presion < 2.0:
            print("Acción: Inyectando presión a la red.")
            presion += 0.5

        elif 2.0 <= presion <= 4.5:
            print("Acción: Flujo nominal estabilizado.")
            presion += 0.1

        else:
            print("Acción: Purga de emergencia abierta.")
            presion -= 0.8

    return presion


def obtener_estado_presion(presion_psi):
    """Devuelve el estado de supervisión de presión."""

    if presion_psi >= 45.0:
        return "CRITICO"

    return "NORMAL"
