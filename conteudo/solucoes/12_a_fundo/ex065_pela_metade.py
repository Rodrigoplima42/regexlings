# Exercício 65: O número pela metade
#
# O (?<!...) recusa o que tem algo antes. Só que a regex, se não puder começar
# em um lugar, tenta o seguinte, e pode achar um resto:
#
#   (?<!-)\d+    em "-25", acha "5"
#
# Foi o que houve aqui. Ache as quantidades, e não os preços.

import teste

padrao = r"(?<!R\$ )\b\d+"

teste.acha(padrao, "3 caixas por R$ 250", "3")
teste.acha(padrao, "R$ 80 em 12 vezes", "12")
