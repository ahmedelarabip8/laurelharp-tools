"""Ngramas de palabras y de letras, con sus cuentas."""

from __future__ import annotations

import re

__all__ = ["cuenta", "frecuentes", "ngramas", "palabras", "parecido"]


RE_PALABRA = re.compile(r"\w+")


def palabras(texto: str) -> list[str]:
    """Parte el texto en palabras en minusculas y sin signos."""
    return RE_PALABRA.findall(texto.lower())


def ngramas(secuencia, n: int = 2) -> list[tuple]:
    """Ventanas seguidas de n elementos, una por cada sitio posible."""
    if n < 1:
        raise ValueError("n tiene que ser 1 o mas")
    items = list(secuencia)
    return [tuple(items[i:i + n]) for i in range(len(items) - n + 1)]


def cuenta(secuencia, n: int = 2) -> dict[tuple, int]:
    """Reparto de ngramas: cada tupla con las veces que aparece."""
    salida = {}
    for grama in ngramas(secuencia, n):
        salida[grama] = salida.get(grama, 0) + 1
    return salida


def frecuentes(secuencia, n: int = 2, cuantos: int = 5) -> list[tuple]:
    """Los ngramas que mas salen; a igualdad de cuenta, por orden."""
    if cuantos < 1:
        raise ValueError("cuantos tiene que ser 1 o mas")
    pares = cuenta(secuencia, n).items()
    return sorted(pares, key=lambda par: (-par[1], par[0]))[:cuantos]


def parecido(una: str, otra: str, n: int = 2) -> float:
    """Jaccard sobre los ngramas de letras: 1 es igual, 0 es nada en comun."""
    juego, otro = set(ngramas(una, n)), set(ngramas(otra, n))
    if not juego and not otro:
        return 0.0
    return round(len(juego & otro) / len(juego | otro), 2)
