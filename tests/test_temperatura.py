<<<<<<< HEAD
=======

>>>>>>> origin/develop
import unittest

from modulos.filtrado_termico import (
    filtrar_ruido_termico,
    TEMPERATURAS_CALDERA
)


class TestFiltradoTermico(unittest.TestCase):

    def test_cantidad_lecturas(self):
        resultado = filtrar_ruido_termico()

        self.assertEqual(len(resultado), 10000)

    def test_resultado_final(self):
        resultado = filtrar_ruido_termico()

        self.assertAlmostEqual(
            resultado[-1],
            113.64,
            places=5
        )

    def test_lista_no_vacia(self):
        resultado = filtrar_ruido_termico()

        self.assertTrue(len(resultado) > 0)


if __name__ == "__main__":
<<<<<<< HEAD
    unittest.main()
=======
    unittest.main()
>>>>>>> origin/develop
