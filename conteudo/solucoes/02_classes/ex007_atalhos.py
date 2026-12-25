# Exercício 7: Os atalhos
#
# Algumas classes são tão usadas que têm um atalho:
#
#   \d    acha "7", não acha "x"
#   \w    acha "x", "7" e "_", não acha "!"
#   \s    acha " ", não acha "x"
#
# \d é um algarismo; \w é uma letra, um algarismo ou o _ ; e \s é um espaço, um
# tab ou um fim de linha. Com a letra maiúscula, é o contrário: \D é tudo o que
# não é algarismo.
#
# Ache os horários, com dois algarismos de cada lado do h.

import teste

padrao = r"\d\dh\d\d"

teste.acha(padrao, "aberto das 08h30 às 18h00", "08h30", "18h00")
teste.nada(padrao, "0830", "xxhyy")
