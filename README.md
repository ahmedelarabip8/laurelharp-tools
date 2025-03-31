# laurelharp-tools

Ngramas de palabras y de letras, con cuentas y parecido entre textos.

## Uso

```python
from ngramas import frecuentes, ngramas, palabras, parecido

ngramas("abc")                    # [("a", "b"), ("b", "c")]
frecuentes(palabras(texto), 2, 3)
parecido("motocicleta", "motocicletas")
```
