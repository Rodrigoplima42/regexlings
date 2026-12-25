# Exercício 17: Tudo até o próximo
#
# Outro jeito de não passar do ponto é dizer o que não pode aparecer no meio:
#
#   \([^)]*\)    acha "(um)" e "()", não acha "(um"
#
# Ali está escrito: abre parêntese, zero ou mais símbolos que não sejam o de
# fechar, e fecha. Além de ser claro, aceita o fim de linha, que o ponto
# recusa.
#
# Ache cada fala entre aspas. O padrão está entre aspas simples porque há aspas
# duplas dentro dele.

import teste

padrao = r'"[^"]*"'

teste.acha(padrao, 'o "sim" e o "não"', '"sim"', '"não"')
teste.acha(padrao, 'disse "oi,\ntudo bem?"', '"oi,\ntudo bem?"')
