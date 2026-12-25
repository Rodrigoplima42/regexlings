# Exercício 8: Tudo, menos isto
#
# Com ^ logo depois do [, os colchetes aceitam qualquer símbolo que não esteja
# neles:
#
#   [^0-9]    acha "x" e "!", não acha "7"
#
# Ache os símbolos que não são nem letra minúscula nem espaço.

import teste

padrao = r"[^a-z ]"

teste.acha(padrao, "oi! tudo bem?", "!", "?")
teste.nada(padrao, "tudo certo")
