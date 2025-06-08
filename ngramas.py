import re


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
