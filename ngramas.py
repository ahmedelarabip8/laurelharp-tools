import re


RE_PALABRA = re.compile(r"\w+")


def palabras(texto):
    """Parte el texto en palabras en minusculas y sin signos."""
    return RE_PALABRA.findall(texto.lower())


def ngramas(secuencia, n=2):
    """Ventanas seguidas de n elementos, una por cada sitio posible."""
    items = list(secuencia)
    return [tuple(items[i:i + n]) for i in range(len(items) - n + 1)]
