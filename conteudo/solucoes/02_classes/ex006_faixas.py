# Exercício 6: De um até outro
#
# Dentro dos colchetes, um traço forma uma faixa. Dá para juntar várias:
#
#   [a-f]       acha "a" e "f", não acha "g" nem "A"
#   [a-zA-Z]    acha "g" e "A", não acha "5"
#
# No xadrez, uma casa é uma coluna, de a até h, e uma linha, de 1 a 8. Ache as
# casas que existem.

import teste

padrao = r"[a-h][1-8]"

teste.acha(padrao, "peão em e2, torre em h8", "e2", "h8")
teste.nada(padrao, "z3", "a9", "b0")
