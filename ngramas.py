import re


RE_PALABRA = re.compile(r"\w+")


def palabras(texto):
    """Parte el texto en palabras en minusculas y sin signos."""
    return RE_PALABRA.findall(texto.lower())
