# Exercício 2: Maiúscula é outra letra
#
# Cada símbolo do padrão precisa aparecer igual no texto. Uma maiúscula não é
# igual a uma minúscula, e uma letra com acento não é igual a uma sem:
#
#   Zé    acha "Zé", não acha "zé" nem "Ze"
#
# Espaços também contam. Ache o nome da cidade do jeito que ele está nos
# textos.

import teste

padrao = r"São Luís"

teste.acha(padrao, "moro em São Luís", "São Luís")
teste.nada(padrao, "sao luis", "SÃO LUÍS")
