# laurelharp-tools

![tests](https://github.com/ahmedelarabip8/laurelharp-tools/actions/workflows/tests.yml/badge.svg)

Ngramas de palabras y de letras, con cuentas y parecido entre textos.

## Uso

```python
from ngramas import frecuentes, ngramas, palabras, parecido

ngramas("abc")                    # [("a", "b"), ("b", "c")]
frecuentes(palabras(texto), 2, 3)
parecido("motocicleta", "motocicletas")
```

## Estructura

```
ngramas.py  modulo principal
tests/      tests con pytest
docs/       notas de diseno
```

## API

| funcion | que devuelve |
| --- | --- |
| `palabras(texto)` | las palabras del texto en minusculas, sin signos |
| `ngramas(secuencia, n)` | las ventanas seguidas de n elementos, como tuplas |
| `cuenta(secuencia, n)` | cuantas veces sale cada ngrama |
| `frecuentes(secuencia, n, cuantos)` | los ngramas que mas salen, de mas a menos |
| `parecido(una, otra, n)` | el parecido de 0 a 1 entre las dos cadenas |
