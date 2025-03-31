from ngramas import palabras


def test_palabras():
    assert palabras("Hola, mundo!") == ["hola", "mundo"]
    assert palabras("") == []


def test_palabras_deja_pasar_digitos_y_acentos():
    assert palabras("El año 2024 fue raro") == ["el", "año", "2024",
                                                "fue", "raro"]
