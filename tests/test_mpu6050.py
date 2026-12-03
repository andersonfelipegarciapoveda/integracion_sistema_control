import unittest

from modulos.sensor_mpu6050 import consultar_registro


class TestMPU6050(unittest.TestCase):
    def test_registro_existente(self):
        datos_registro = consultar_registro("0x3B")

        self.assertIsNotNone(datos_registro)
        self.assertEqual(
            datos_registro["nombre_registro"],
            "ACCEL_XOUT_H",
        )

    def test_registro_inexistente(self):
        datos_registro = consultar_registro("0x99")

        self.assertIsNone(datos_registro)


if __name__ == "__main__":
    unittest.main()
