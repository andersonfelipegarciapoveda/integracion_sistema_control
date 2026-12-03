
import unittest

from modulos.control_presion import ejecutar_escenario_presion


class TestControlPresion(unittest.TestCase):

    def test_escenario_presion(self):
        resultado = ejecutar_escenario_presion()

        self.assertAlmostEqual(resultado, 2.9, places=5)


if __name__ == "__main__":
    unittest.main()
