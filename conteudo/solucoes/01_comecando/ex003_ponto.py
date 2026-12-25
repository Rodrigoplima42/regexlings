# Exercício 3: Um símbolo qualquer
#
# O ponto vale por um símbolo, seja qual for: letra, algarismo, espaço...
#
#   p.to    acha "pato", "peto" e "p2to", não acha "pto"
#
# Ache "mala", "mola" e "mula" com um padrão só.

import teste

padrao = r"m.la"

teste.acha(padrao, "a mala, a mola e a mula", "mala", "mola", "mula")
teste.nada(padrao, "mla")  # o ponto não aceita a falta do símbolo
