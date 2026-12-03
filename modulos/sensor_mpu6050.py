from datos.diccionario_registros import REGISTRO_MPU


def consultar_registro(direccion_registro):
    """Consulta la información de un registro del MPU6050."""

    datos_registro = REGISTRO_MPU.get(direccion_registro)

    if datos_registro is None:
        print("La dirección no existe en el mapa.")
        return None

    print("Dirección:", direccion_registro)
    print(
        "Nombre:",
        datos_registro.get("nombre_registro", "No disponible"),
    )
    print("Máscara:", hex(datos_registro.get("mascara_bits", 0)))
    print(
        "Frecuencia:",
        datos_registro.get("frecuencia_muestreo", 0),
        "Hz",
    )

    return datos_registro


def mostrar_registros():
    """Muestra los registros disponibles del MPU6050."""

    print("Mapa de registros del MPU6050")

    for direccion_registro, datos_registro in REGISTRO_MPU.items():
        print(
            direccion_registro,
            "-",
            datos_registro["nombre_registro"],
        )
