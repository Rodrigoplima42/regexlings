# Exercício 14: Quantidade exata
#
# Um número entre chaves diz quantas vezes repetir o que vem antes:
#
#   \d{4}    acha "2026", não acha "202"
#
# Ache o CEP inteiro: cinco algarismos, um traço e mais três algarismos.

import teste

padrao = r"\d{5}-\d{3}"

teste.acha(padrao, "CEP 01001-000", "01001-000")
teste.nada(padrao, "01001000", "1001-000")
