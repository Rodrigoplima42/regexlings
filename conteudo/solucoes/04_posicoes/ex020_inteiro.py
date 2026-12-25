# Exercício 20: Do começo ao fim
#
# Com ^ e $ juntos, o texto inteiro precisa caber no padrão. É assim que se
# confere o que alguém digitou:
#
#   ^\d{4}$    acha "2026", não acha "ano 2026"
#
# Um apelido tem de 3 a 10 letras minúsculas, e mais nada. Recuse os outros.

import teste

padrao = r"^[a-z]{3,10}$"

teste.acha(padrao, "marina", "marina")
teste.nada(padrao, "bia2026", "ana maria", "oi")
