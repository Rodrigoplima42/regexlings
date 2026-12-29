# Exercício 41: O mesmo dado, de dois jeitos
#
# Daqui em diante, os padrões são os que aparecem em programas de verdade.
# Neles, o mesmo dado costuma vir escrito de mais de um jeito:
#
#   \d{2}/?\d{4}    acha "12/2026" e "122026", não acha "12-2026"
#
# Ache o CEP com ou sem o traço. Mas cuidado: um número de nove algarismos não
# é um CEP com sobra.

import teste

padrao = r"\b\d{5}-?\d{3}\b"

teste.acha(padrao, "de 01001-000 para 20040002", "01001-000", "20040002")
teste.nada(padrao, "protocolo 123456789", "0100-1000")
