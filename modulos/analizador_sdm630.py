"""Consulta segura del analizador de redes Eastron SDM630.

Aporte de Lina Marcela Usma López (Tarea 3, Escenario 4). Las
funciones usan nombres terminados en _sdm para no chocar con
consultar_registro() y mostrar_registros() del módulo MPU6050.
"""

from datos.diccionario_registros import ALIAS_SDM630, REGISTRO_SDM630


def obtener_direccion_sdm(consulta):
    """Convierte un nombre o una dirección escrita a su clave."""

    texto = consulta.strip().lower()

    return ALIAS_SDM630.get(texto, texto.upper().replace("0X", "0x"))


def consultar_registro_sdm(consulta):
    """Busca un registro con .get() y lo muestra si existe."""

    direccion = obtener_direccion_sdm(consulta)
    registro = REGISTRO_SDM630.get(direccion)

    if registro is None:
        print("Consulta no válida:", consulta)
        return None

    print("\n--- REGISTRO ENCONTRADO ---")
    print("Dirección:", direccion)
    print("Variable:", registro.get("variable", "No disponible"))
    print("Fase:", registro.get("fase", "No disponible"))
    print("Formato:", registro.get("formato_dato", "No disponible"))
    print(
        "Umbral de alarma:",
        registro.get("umbral_alarma", "No disponible"),
        registro.get("unidad", ""),
    )

    return registro


def evaluar_alarma_sdm(consulta, lectura):
    """Compara una lectura con el umbral del registro consultado."""

    registro = REGISTRO_SDM630.get(obtener_direccion_sdm(consulta))

    if registro is None:
        return "SIN REGISTRO"

    if lectura > registro["umbral_alarma"]:
        print(
            f"[ALERTA] {registro['variable']}: {lectura} "
            f"{registro['unidad']} supera {registro['umbral_alarma']}"
        )
        return "ALERTA"

    print(f"[OK] {registro['variable']}: {lectura} {registro['unidad']}")
    return "NORMAL"


def mostrar_registros_sdm():
    """Muestra el mapa de registros disponibles del SDM630."""

    print("Mapa de registros del Eastron SDM630")

    for direccion, registro in REGISTRO_SDM630.items():
        print(direccion, "-", registro["variable"])


def consulta_interactiva_sdm(maximo_intentos=3):
    """Versión interactiva del script de la Tarea 3 (con input)."""

    for _ in range(maximo_intentos):
        consulta = input(
            "\nEscribe una dirección (0x00, 0x06, 0x46) "
            "o un nombre (voltaje, corriente, frecuencia): "
        )

        if consultar_registro_sdm(consulta) is not None:
            return True

        print("Intenta nuevamente.")

    print("\nSe alcanzó el máximo de intentos. Programa finalizado.")
    return False
