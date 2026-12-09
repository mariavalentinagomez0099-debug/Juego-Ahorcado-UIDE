"""Capa de datos: selección aleatoria de palabras a partir de un JSON local."""
import json
import random
from pathlib import Path

RUTA_DATOS = Path(__file__).resolve().parent.parent / "datos" / "palabras.json"


class BancoPalabras:
    def __init__(self, ruta: Path = RUTA_DATOS):
        try:
            self.registros = json.loads(Path(ruta).read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as error:
            raise ValueError(f"No se pudo cargar el banco de palabras: {error}") from error
        if not isinstance(self.registros, list) or not self.registros:
            raise ValueError("El banco de palabras está vacío o es inválido.")
        for fila in self.registros:
            if not isinstance(fila, dict) or not all(
                k in fila for k in ("palabra", "categoria", "dificultad")
            ):
                raise ValueError("Hay palabras sin los campos obligatorios.")

    def categorias(self) -> list[str]:
        return sorted({x["categoria"] for x in self.registros})

    def dificultades(self) -> list[str]:
        return ["Fácil", "Media", "Difícil"]

    def elegir(self, categoria: str, dificultad: str, rng=None) -> str:
        candidatas = [x["palabra"] for x in self.registros
                      if x["categoria"] == categoria and x["dificultad"] == dificultad]
        if not candidatas:
            raise ValueError("No hay palabras para esa categoría y dificultad.")
        return (rng or random).choice(candidatas)
