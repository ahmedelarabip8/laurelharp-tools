"""Ngramas de palabras y de letras, con sus cuentas."""

import re

__all__ = ["cuenta", "ngramas", "palabras"]


RE_PALABRA = re.compile(r"\w+")


def palabras(texto):
    """Parte el texto en palabras en minusculas y sin signos."""
    return RE_PALABRA.findall(texto.lower())


def ngramas(secuencia, n=2):
    """Ventanas seguidas de n elementos, una por cada sitio posible."""
    if n < 1:
        raise ValueError("n tiene que ser 1 o mas")
    items = list(secuencia)
    return [tuple(items[i:i + n]) for i in range(len(items) - n + 1)]


def cuenta(secuencia, n=2):
    """Reparto de ngramas: cada tupla con las veces que aparece."""
    salida = {}
    for grama in ngramas(secuencia, n):
        salida[grama] = salida.get(grama, 0) + 1
    return salida
