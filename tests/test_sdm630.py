import unittest

from modulos.analizador_sdm630 import (
    consultar_registro_sdm,
    evaluar_alarma_sdm,
)


class TestAnalizadorSDM630(unittest.TestCase):
    def test_consulta_por_direccion(self):
        registro = consultar_registro_sdm("0x06")

        self.assertEqual(registro["variable"], "Corriente L1")

    def test_consulta_por_nombre(self):
        registro = consultar_registro_sdm("Frecuencia")

        self.assertEqual(registro["umbral_alarma"], 52.0)

    def test_consulta_invalida(self):
        self.assertIsNone(consultar_registro_sdm("0x99"))

    def test_alarma_voltaje(self):
        self.assertEqual(evaluar_alarma_sdm("voltaje", 262.0), "ALERTA")
        self.assertEqual(evaluar_alarma_sdm("voltaje", 220.0), "NORMAL")


if __name__ == "__main__":
    unittest.main()
