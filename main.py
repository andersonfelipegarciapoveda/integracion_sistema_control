from modulos.control_presion import (
    ejecutar_escenario_presion,
    verificar_presion,
)
from modulos.filtrado_termico import mostrar_resultados
from modulos.sensor_mpu6050 import consultar_registro, mostrar_registros


def ejecutar_sistema():
    """Ejecuta los módulos integrados del sistema de control."""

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
    ejecutar_sistema()
