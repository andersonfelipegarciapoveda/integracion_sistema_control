import unittest

from modulos.control_presion import ejecutar_escenario_presion


class TestControlPresion(unittest.TestCase):
    def test_escenario_presion(self):
        presion_final = ejecutar_escenario_presion()

        self.assertAlmostEqual(presion_final, 2.9, places=5)


if __name__ == "__main__":
    unittest.main()
