# Exercício 23: Um ou outro
#
# A barra em pé separa alternativas:
#
#   sim|não    acha "sim" e "não", não acha "talvez"
#
# Ache os dois dias do fim de semana.

import teste

padrao = r"sábado domingo"

teste.acha(padrao, "abre sábado e domingo", "sábado", "domingo")
teste.nada(padrao, "segunda")
