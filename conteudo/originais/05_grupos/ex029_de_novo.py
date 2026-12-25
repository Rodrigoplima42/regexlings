# Exercício 29: O mesmo de novo
#
# \1 vale pelo texto que o primeiro par de parênteses guardou. Não é "outro
# igual ao padrão", e sim "exatamente o mesmo texto":
#
#   (\d)\1    acha "77", não acha "78"
#
# Ao escrever, é comum repetir uma palavra sem querer. Ache as repetidas.

import teste

padrao = r"\b(\w+) \w+\b"

teste.acha(padrao, "eu vi que que ele saiu", "que que")
teste.nada(padrao, "casa casaco", "um dois")
