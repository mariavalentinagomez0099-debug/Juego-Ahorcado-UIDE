"""Pruebas unitarias de la lógica sin abrir ventanas."""
import unittest
from src.juego import PartidaAhorcado, normalizar_letra
from src.palabras import BancoPalabras


class PruebasJuego(unittest.TestCase):
    def setUp(self):
        self.juego = PartidaAhorcado("GATO", "Animales", "Fácil")

    def test_inicio(self):
        self.assertEqual(self.juego.palabra_oculta, "_ _ _ _")
        self.assertEqual(self.juego.intentos_restantes, 6)
        self.assertEqual(self.juego.estado, "jugando")

    def test_acierto_revela_todas_apariciones(self):
        juego = PartidaAhorcado("CASA", "Naturaleza", "Fácil")
        resultado = juego.intentar("a")
        self.assertTrue(resultado.acertada)
        self.assertEqual(juego.palabra_oculta, "_ A _ A")
        self.assertEqual(juego.errores, 0)

    def test_error_descuenta_uno(self):
        self.juego.intentar("Z")
        self.assertEqual(self.juego.errores, 1)
        self.assertEqual(self.juego.intentos_restantes, 5)

    def test_letra_repetida_no_descuenta(self):
        self.juego.intentar("Z")
        resultado = self.juego.intentar("z")
        self.assertEqual(resultado.estado, "repetida")
        self.assertEqual(self.juego.errores, 1)

    def test_entrada_invalida_no_descuenta(self):
        for entrada in ("5", "12", "AB", "", "!"):
            self.assertEqual(self.juego.intentar(entrada).estado, "invalida")
        self.assertEqual(self.juego.errores, 0)

    def test_victoria(self):
        for letra in "GA":
            self.juego.intentar(letra)
        for letra in "TO":
            self.juego.intentar(letra)
        self.assertEqual(self.juego.estado, "ganada")
        self.assertEqual(self.juego.palabra_oculta, "G A T O")

    def test_derrota_sexto_error(self):
        for letra in "BCDFHI":
            self.juego.intentar(letra)
        self.assertEqual(self.juego.estado, "perdida")
        self.assertEqual(self.juego.errores, 6)
        self.assertEqual(self.juego.intentos_restantes, 0)

    def test_fin_bloquea_intentos(self):
        for letra in "BCDFHI":
            self.juego.intentar(letra)
        respuesta = self.juego.intentar("G")
        self.assertEqual(respuesta.estado, "finalizada")
        self.assertNotIn("G", self.juego.letras_utilizadas)

    def test_acentos_y_enie(self):
        self.assertEqual(normalizar_letra("á"), "A")
        self.assertEqual(normalizar_letra("ñ"), "Ñ")

    def test_banco_filtrado(self):
        banco = BancoPalabras()
        for categoria in banco.categorias():
            for dificultad in banco.dificultades():
                palabra = banco.elegir(categoria, dificultad)
                self.assertTrue(any(r["palabra"] == palabra and r["categoria"] == categoria
                                    and r["dificultad"] == dificultad for r in banco.registros))

    def test_categoria_inexistente(self):
        with self.assertRaises(ValueError):
            BancoPalabras().elegir("Inexistente", "Fácil")


if __name__ == "__main__":
    unittest.main()
