from ngramas import ngramas, palabras


def test_palabras():
    assert palabras("Hola, mundo!") == ["hola", "mundo"]
    assert palabras("") == []


def test_palabras_deja_pasar_digitos_y_acentos():
    assert palabras("El año 2024 fue raro") == ["el", "año", "2024",
                                                "fue", "raro"]


def test_ngramas():
    assert ngramas("abc") == [("a", "b"), ("b", "c")]
    assert ngramas([1, 2, 3], 3) == [(1, 2, 3)]


def test_ngramas_cuando_no_cabe_ninguna_ventana():
    assert ngramas("ab", 3) == []
