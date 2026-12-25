# Exercício 37: Todos de uma vez
#
# re.findall devolve uma lista com tudo o que achou:
#
#   re.findall(r"\d+", "3 gatos, 12 peixes")    dá ["3", "12"]
#
# Só que, se houver um grupo no padrão, a lista traz o que o grupo guardou, e
# não o trecho inteiro. É um engano muito comum.
#
# Faça a lista trazer os verbos inteiros.

import re

import teste

texto = "lendo na rede e sorrindo"

verbos = re.findall(r"\w+(?:a|e|i)ndo", texto)

teste.igual(verbos, ["lendo", "sorrindo"])
