# Exercício 76: De 0 a 10
#
# Quem escreveu este padrão queria aceitar notas de 0 a 10. Mas os colchetes
# valem por um símbolo só, e [0-10] é outra coisa: a faixa de 0 a 1, e mais um
# 0.
#
# Conserte.

import teste

padrao = r"^(?:\d|10)$"

teste.acha(padrao, "7", "7")
teste.acha(padrao, "10", "10")
teste.acha(padrao, "0", "0")
teste.nada(padrao, "11", "100", "07")
