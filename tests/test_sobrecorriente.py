import unittest

from modulos.alertas_sobrecorriente import buscar_valor_critico


class TestSobrecorriente(unittest.TestCase):
    def test_lectura_registrada(self):
        self.assertTrue(buscar_valor_critico(12.8))

    def test_lectura_critica(self):
        self.assertTrue(buscar_valor_critico(30.2))

    def test_lectura_no_registrada(self):
        self.assertFalse(buscar_valor_critico(99.9))


if __name__ == "__main__":
    unittest.main()
