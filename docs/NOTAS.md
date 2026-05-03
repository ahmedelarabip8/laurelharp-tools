# Notas de diseno

Los ngramas se devuelven como tuplas y no como cadenas para que la
misma funcion valga igual sobre letras y sobre listas de palabras. Una tupla
tambien sirve de clave de diccionario, que es justo lo que hace falta para
contar.

parecido() usa el coeficiente de Jaccard sobre los ngramas de letras:
mira que ventanas comparten las dos cadenas sin importar el orden ni cuantas
veces se repiten. Va bien para erratas y titulos cortos, y mal para textos
largos, donde casi todo el mundo comparte los mismos bigramas.

palabras() no es un tokenizador de verdad: parte por \w+, asi que los
digitos y el guion bajo cuentan como parte de la palabra y los acentos se
quedan. Para castellano normal es suficiente y, sobre todo, es predecible.
