# Exercício 63: Um por cima do outro
#
# Cada letra só pode ser usada por um achado, e por isso "banana" tem um "ana"
# só. Mas uma condição não gasta letras, e o que está em parênteses dentro dela
# fica guardado:
#
#   (?=(\d\d))    em "123", guarda "12" e depois "23"
#
# Guarde os três "aba" deste texto.

import teste

padrao = r"(?=(aba))"

teste.grupos(padrao, "abababa", ("aba",), ("aba",), ("aba",))
