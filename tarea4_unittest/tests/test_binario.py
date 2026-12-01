import unittest

from conversion.funciones import esBinario


class TestEsBinario(unittest.TestCase):

    def test_validos(self):
        for cadena in ["1001", "0", "1", "00001111", "1" * 1000]:
            with self.subTest(cadena=cadena):
                self.assertIs(esBinario(cadena), True)

    def test_cadenas_invalidas(self):
        casos = ["Hola", "102", "10 01", " 1001", "1001\n", "-101", "+1",
                 "10.1", "0b101", "1_0", "\uff11\uff10", "", " "]
        for cadena in casos:
            with self.subTest(cadena=cadena):
                self.assertIs(esBinario(cadena), False)

    def test_tipos_no_deseados(self):
        for valor in [None, 1001, 1.0, True, b"1001", ["1", "0"]]:
            with self.subTest(valor=valor):
                self.assertIs(esBinario(valor), False)


if __name__ == "__main__":
    unittest.main()
