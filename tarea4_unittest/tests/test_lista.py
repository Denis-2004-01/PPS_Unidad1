import unittest

from validacion.funciones import estaEnLista, estaEnRango


class TestEstaEnRango(unittest.TestCase):

    def test_dentro_y_limites(self):
        for caso in [(5, 1, 10), (1, 1, 10), (10, 1, 10), (-5, -10, 0),
                     (5, 5, 5), (2.5, 1, 3)]:
            with self.subTest(caso=caso):
                self.assertIs(estaEnRango(*caso), True)

    def test_fuera(self):
        for caso in [(0, 1, 10), (11, 1, 10), (-15, -10, 0), (10.001, 1, 10)]:
            with self.subTest(caso=caso):
                self.assertIs(estaEnRango(*caso), False)

    def test_rango_invertido(self):
        with self.assertRaises(ValueError):
            estaEnRango(5, 10, 1)

    def test_tipos_incompatibles(self):
        for caso in [("5", 1, 10), (None, 1, 10), (5, None, 10), (5, 1, "10")]:
            with self.subTest(caso=caso):
                with self.assertRaises(TypeError):
                    estaEnRango(*caso)


class TestEstaEnLista(unittest.TestCase):

    def test_presente(self):
        self.assertIs(estaEnLista(10, [3, 7, 10, 15]), True)
        self.assertIs(estaEnLista("a", ["a", "b"]), True)
        self.assertIs(estaEnLista(None, [None]), True)

    def test_ausente(self):
        self.assertIs(estaEnLista(99, [3, 7, 10]), False)
        self.assertIs(estaEnLista(10, []), False)
        self.assertIs(estaEnLista("10", [10, 20]), False)
        self.assertIs(estaEnLista(1, [[1]]), False)

    def test_no_es_una_lista(self):
        for valor in [None, 5]:
            with self.subTest(lista=valor):
                with self.assertRaises(TypeError):
                    estaEnLista(1, valor)


if __name__ == "__main__":
    unittest.main()
