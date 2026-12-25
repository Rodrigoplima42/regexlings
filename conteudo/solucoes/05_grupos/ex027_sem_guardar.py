# Exercício 27: Agrupar sem guardar
#
# Às vezes os parênteses só servem para agrupar, e o que eles guardam
# atrapalha. Com ?: logo depois de abrir, eles agrupam e não guardam nada:
#
#   (?:bom|boa) (\w+)    em "boa tarde", guarda só "tarde"
#
# O preço pode estar em R$ ou em US$. Guarde só o número.

import teste

padrao = r"(?:R|US)\$ (\d+)"

teste.grupos(padrao, "R$ 50 ou US$ 10", ("50",), ("10",))
