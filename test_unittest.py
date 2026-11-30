import unittest
from binario import esBinario
from lista import estaEnRango, estaEnLista


class TestFuncionesPractica(unittest.TestCase):

    # --- Tests para esBinario ---
    def test_esBinario_validos(self):
        self.assertTrue(esBinario("1001"))
        self.assertTrue(esBinario("0"))
        self.assertTrue(esBinario("1"))
        self.assertTrue(esBinario("00001111"))

    def test_esBinario_invalidos(self):
        self.assertFalse(esBinario("Hola"))
        self.assertFalse(esBinario("102"))
        self.assertFalse(esBinario("10 01"))
        self.assertFalse(esBinario("-101"))
        self.assertFalse(esBinario(""))

    def test_esBinario_tipos_no_deseados(self):
        self.assertFalse(esBinario(None))
        self.assertFalse(esBinario(1001))
        self.assertFalse(esBinario(["1", "0"]))

    # --- Tests para estaEnRango ---
    def test_estaEnRango_dentro_y_limites(self):
        self.assertTrue(estaEnRango(5, 1, 10))
        self.assertTrue(estaEnRango(1, 1, 10))   # Límite inferior
        self.assertTrue(estaEnRango(10, 1, 10))  # Límite superior
        self.assertTrue(estaEnRango(-5, -10, 0)) # Negativos

    def test_estaEnRango_fuera(self):
        self.assertFalse(estaEnRango(0, 1, 10))
        self.assertFalse(estaEnRango(11, 1, 10))
        self.assertFalse(estaEnRango(-15, -10, 0))

    def test_estaEnRango_invalido(self):
        with self.assertRaises(ValueError):
            estaEnRango(5, 10, 1)  # Mínimo mayor que máximo
        with self.assertRaises(TypeError):
            estaEnRango("5", 1, 10)  # Tipo incompatible

    # --- Tests para estaEnLista ---
    def test_estaEnLista_presente(self):
        self.assertTrue(estaEnLista(10, [3, 7, 10, 15]))
        self.assertTrue(estaEnLista("a", ["a", "b", "c"]))

    def test_estaEnLista_ausente_y_borde(self):
        self.assertFalse(estaEnLista(99, [3, 7, 10, 15]))
        self.assertFalse(estaEnLista(10, []))  # Lista vacía
        self.assertFalse(estaEnLista("10", [10, 20]))  # Distinto tipo


if __name__ == "__main__":
    unittest.main()
