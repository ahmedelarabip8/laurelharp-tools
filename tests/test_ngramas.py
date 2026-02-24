import pytest

from ngramas import cuenta, frecuentes, ngramas, palabras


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


def test_ngramas_con_una_n_que_no_vale():
    with pytest.raises(ValueError):
        ngramas("abc", 0)


def test_cuenta():
    assert cuenta("abab") == {("a", "b"): 2, ("b", "a"): 1}


def test_cuenta_sobre_palabras():
    assert cuenta(palabras("ir y venir y venir"))[("y", "venir")] == 2


def test_frecuentes():
    assert frecuentes("abab", 2, 1) == [(("a", "b"), 2)]


def test_frecuentes_rompe_el_empate_por_orden():
    trozos = palabras("ir y venir y venir")
    assert frecuentes(trozos, 2, 2) == [(("y", "venir"), 2),
                                        (("ir", "y"), 1)]


def test_frecuentes_con_un_cuantos_que_no_vale():
    with pytest.raises(ValueError):
        frecuentes("abab", 2, 0)
