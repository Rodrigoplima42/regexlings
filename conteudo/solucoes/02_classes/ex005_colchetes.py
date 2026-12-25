# Exercício 5: Um destes
#
# Os colchetes valem por um símbolo só, que pode ser qualquer um dos que estão
# dentro deles:
#
#   gat[oa]    acha "gato" e "gata", não acha "gate"
#
# Ache "menino" e "menina", e mais nada.

import teste

padrao = r"menin[oa]"

teste.acha(padrao, "o menino e a menina", "menino", "menina")
teste.nada(padrao, "menin!", "menine")
