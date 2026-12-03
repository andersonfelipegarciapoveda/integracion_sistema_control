<<<<<<< HEAD
=======

>>>>>>> origin/develop
from datos.diccionario_registros import REGISTRO_MPU


def consultar_registro(direccion):
    """Consulta la información de un registro del MPU6050."""

    registro = REGISTRO_MPU.get(direccion)

    if registro is None:
        print("La dirección no existe en el mapa.")
        return None

    print("Dirección:", direccion)
    print("Nombre:", registro.get("register_name", "No disponible"))
    print("Máscara:", hex(registro.get("bit_mask", 0)))
    print("Frecuencia:", registro.get("sampling_rate", 0), "Hz")

    return registro


def mostrar_registros():
    """Muestra los primeros tres registros disponibles."""

    print("Mapa de registros del MPU6050")

    for direccion in list(REGISTRO_MPU.keys())[:3]:
<<<<<<< HEAD
        print(direccion, "->", REGISTRO_MPU[direccion])
=======
        print(direccion, "->", REGISTRO_MPU[direccion])
>>>>>>> origin/develop
