# Exercício 45: Pontos de três em três
#
# Em R$ 1.250,00, há um ponto a cada três algarismos. Dá para ler assim: de um
# a três algarismos e, depois, zero ou mais vezes, um ponto e mais três.
#
#   ^\d{1,3}(?: \d{3})*$    acha "7" e "12 345 678", não acha "1 23"
#
# Ache os preços inteiros, com os centavos.

import teste

padrao = r"R\$ \d{1,3}(?:\.\d{3})*,\d{2}"

teste.acha(padrao, "era R$ 1.250,00 e caiu para R$ 980,50", "R$ 1.250,00", "R$ 980,50")
teste.acha(padrao, "vendido por R$ 1.034.900,00", "R$ 1.034.900,00")
teste.nada(padrao, "R$ 1.25,00", "R$ 50")
