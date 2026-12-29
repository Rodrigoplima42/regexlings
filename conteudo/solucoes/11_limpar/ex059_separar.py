# Exercício 59: Cortar em pedaços
#
# A re.split corta o texto em cada lugar que o padrão acha, e o que ele achou
# some:
#
#   re.split(r"-", "a-b-c")    dá ["a", "b", "c"]
#
# Esta lista foi escrita com vírgula, ponto e vírgula e barra, às vezes com
# espaços em volta. Separe os itens, sem os espaços.

import re

import teste

compras = "pão, leite;café / mel ,sal"

itens = re.split(r"\s*[,;/]\s*", compras)

teste.igual(itens, ["pão", "leite", "café", "mel", "sal"])
