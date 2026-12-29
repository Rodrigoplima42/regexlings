# Exercício 60: Tudo de uma vez
#
# Para trocar uma palavra pela outra e a outra pela uma, duas trocas seguidas
# não servem: a segunda estraga o que a primeira fez.
#
# A saída é uma troca só, em que o padrão acha as duas palavras e uma função
# escolhe o que pôr. O dicionário trocas já está pronto:
#
#   trocas["quente"]    é "frio"
#
# Complete o padrão e o que a função devolve.

import teste

trocas = {"quente": "frio", "frio": "quente"}


def oposto(achado):
    return trocas[achado[0]]


padrao = r"quente|frio"

teste.troca(padrao, oposto, "café quente, suco frio", "café frio, suco quente")
teste.troca(padrao, oposto, "frio, frio, quente", "quente, quente, frio")
