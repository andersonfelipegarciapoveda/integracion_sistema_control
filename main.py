<<<<<<< HEAD
=======

>>>>>>> origin/develop
from modulos.control_presion import (
    verificar_presion,
    ejecutar_escenario_presion
)

from modulos.sensor_mpu6050 import (
    consultar_registro,
    mostrar_registros
)

from modulos.filtrado_termico import mostrar_resultados


def main():

    print("\n===== SISTEMA INTEGRADO DE CONTROL =====")

    print("\n--- MÓDULO DE PRESIÓN ---")
    verificar_presion(45.0)
    ejecutar_escenario_presion()

    print("\n--- MÓDULO MPU6050 ---")
    consultar_registro("0x3B")
    mostrar_registros()

    print("\n--- MÓDULO DE FILTRADO TÉRMICO ---")
    mostrar_resultados()

    print("\n===== EJECUCIÓN FINALIZADA =====")


if __name__ == "__main__":
<<<<<<< HEAD
    main()
=======
    main()
>>>>>>> origin/develop
