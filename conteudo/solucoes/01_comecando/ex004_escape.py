# Exercício 4: O ponto de verdade
#
# Alguns símbolos têm um papel especial: . ^ $ * + ? { } [ ] ( ) | e a própria
# barra \ . Para achar o símbolo mesmo, ponha uma barra invertida antes dele:
#
#   fim\?    acha "fim?", não acha "fim"
#
# Ache o preço 9.90. O padrão de agora também aceita 9290, porque o ponto dele
# vale por qualquer símbolo.

import teste

padrao = r"9\.90"

teste.acha(padrao, "custa 9.90 cada", "9.90")
teste.nada(padrao, "código 9290", "9-90")
