"""Reglas del Juego del Ahorcado: sin dependencias de la interfaz gráfica."""
from __future__ import annotations
from dataclasses import dataclass
import unicodedata

MAX_ERRORES = 6


def normalizar_letra(texto: str) -> str:
    """Normaliza vocales acentuadas, conserva Ñ y admite solo una letra."""
    if not isinstance(texto, str):
        return ""
    texto = texto.strip().upper()
    texto = "".join(
        "Ñ" if caracter == "Ñ" else "".join(
            base for base in unicodedata.normalize("NFD", caracter)
            if unicodedata.category(base) != "Mn"
        )
        for caracter in texto
    )
    return texto if len(texto) == 1 and ("A" <= texto <= "Z" or texto == "Ñ") else ""


@dataclass(frozen=True)
class ResultadoIntento:
    estado: str  # valida, repetida, invalida, finalizada
    mensaje: str
    acertada: bool = False


class PartidaAhorcado:
    """Guarda estado, procesa intentos y determina victoria o derrota."""

    def __init__(self, palabra: str, categoria: str, dificultad: str):
        palabra = palabra.strip().upper()
        if not palabra or not all(c in "ABCDEFGHIJKLMNÑOPQRSTUVWXYZ" for c in palabra):
            raise ValueError("La palabra debe contener solo letras sin tildes.")
        self.palabra = palabra
        self.categoria = categoria
        self.dificultad = dificultad
        self.letras_utilizadas: set[str] = set()
        self.errores = 0
        self.estado = "jugando"

    @property
    def palabra_oculta(self) -> str:
        return " ".join(c if c in self.letras_utilizadas else "_" for c in self.palabra)

    @property
    def intentos_restantes(self) -> int:
        return MAX_ERRORES - self.errores

    def intentar(self, entrada: str) -> ResultadoIntento:
        if self.estado != "jugando":
            return ResultadoIntento("finalizada", "La partida terminó. Inicia una nueva.")
        letra = normalizar_letra(entrada)
        if not letra:
            return ResultadoIntento("invalida", "Escribe una sola letra de la A a la Z o Ñ.")
        if letra in self.letras_utilizadas:
            return ResultadoIntento("repetida", "Esa letra ya fue utilizada. No pierdes un intento.")
        self.letras_utilizadas.add(letra)
        if letra in self.palabra:
            if all(c in self.letras_utilizadas for c in self.palabra):
                self.estado = "ganada"
                return ResultadoIntento("valida", "¡Ganaste! Descubriste la palabra.", True)
            return ResultadoIntento("valida", f"¡Correcto! La letra {letra} aparece en la palabra.", True)
        self.errores += 1
        if self.errores >= MAX_ERRORES:
            self.estado = "perdida"
            return ResultadoIntento("valida", f"Sin intentos. La palabra era {self.palabra}.")
        return ResultadoIntento("valida", f"La letra {letra} no está en la palabra.")
