import unittest

from validacion.funciones import estaEnLista, estaEnRango


class TestBasico(unittest.TestCase):
    def test_basico(self):
        self.assertTrue(estaEnRango(5, 1, 10))
        self.assertTrue(estaEnLista(7, [3, 7, 10]))


if __name__ == "__main__":
    unittest.main()
