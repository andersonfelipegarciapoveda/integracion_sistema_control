<<<<<<< HEAD
=======

>>>>>>> origin/develop
import unittest

from modulos.sensor_mpu6050 import consultar_registro


class TestMPU6050(unittest.TestCase):

    def test_registro_existente(self):
        resultado = consultar_registro("0x3B")

        self.assertIsNotNone(resultado)
        self.assertEqual(
            resultado["register_name"],
            "ACCEL_XOUT_H"
        )

    def test_registro_inexistente(self):
        resultado = consultar_registro("0x99")

        self.assertIsNone(resultado)


if __name__ == "__main__":
<<<<<<< HEAD
    unittest.main()
=======
    unittest.main()
>>>>>>> origin/develop
