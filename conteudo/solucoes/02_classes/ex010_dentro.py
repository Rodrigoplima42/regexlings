# Exercício 10: Dentro dos colchetes
#
# Ali dentro, quase todos os símbolos perdem o papel especial, e [.] é só um
# ponto. Quem continua mandando é o ] , a barra \ , o ^ no começo e o - no
# meio. Para o traço ser só um traço, ele fica no começo ou no fim:
#
#   [a-c]    acha "b", não acha "-"
#   [ac-]    acha "-", não acha "b"
#
# Ache os sinais das quatro contas.

import teste

padrao = r"[+*/-]"

teste.acha(padrao, "2+3-1*4/2", "+", "-", "*", "/")
teste.nada(padrao, "2,5")
