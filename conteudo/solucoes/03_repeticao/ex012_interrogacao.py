# Exercício 12: Pode ter ou não
#
# O ? torna opcional o que vem logo antes dele:
#
#   mares?    acha "mare" e "mares", não acha "mars"
#
# Ache a palavra com ou sem o traço.

import teste

padrao = r"e-?mail"

teste.acha(padrao, "um e-mail, dois email", "e-mail", "email")
teste.nada(padrao, "e--mail")
