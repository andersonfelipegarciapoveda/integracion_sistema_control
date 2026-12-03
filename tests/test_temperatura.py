import unittest

from modulos.filtrado_termico import filtrar_ruido_termico


class TestFiltradoTermico(unittest.TestCase):
    def test_cantidad_lecturas(self):
        temperaturas_filtradas = filtrar_ruido_termico()

        self.assertEqual(len(temperaturas_filtradas), 10000)

    def test_resultado_final(self):
        temperaturas_filtradas = filtrar_ruido_termico()

        self.assertAlmostEqual(
            temperaturas_filtradas[-1],
            113.64,
            places=5,
        )

    def test_lista_no_vacia(self):
        temperaturas_filtradas = filtrar_ruido_termico()

        self.assertTrue(len(temperaturas_filtradas) > 0)


if __name__ == "__main__":
    unittest.main()
