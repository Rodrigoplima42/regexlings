# Exercício 84: O que pegou, pegou
#
# Uma repetição comum devolve símbolos se o resto não couber. Com um + a mais,
# ela não devolve nada, e se chama possessiva:
#
#   \d+\d     acha "123"
#   \d++\d    não acha "123"
#
# Isso evita trabalho e também resultados estranhos. Aqui, a condição recusa
# "10", mas o \d+ devolve o 0 e tenta de novo com "1", que serve.
#
# Ache só os números que não são quilos.

import teste

padrao = r"\d++(?! kg)"

teste.acha(padrao, "10 kg em 3 caixas", "3")
teste.acha(padrao, "250 m de fio, 75 kg de cobre", "250")
