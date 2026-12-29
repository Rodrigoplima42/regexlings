# Exercício 79: O comentário comeu o padrão
#
# Alguém ligou o re.VERBOSE para comentar um padrão que funcionava, e ele
# deixou de funcionar. Com essa opção, dois símbolos mudam de papel:
#
# - o espaço deixa de contar, e um de verdade vira [ ]
# - o # começa um comentário, e um de verdade vira \# ou [#]
#
# Conserte as duas linhas do padrão.

import re

import teste

padrao = re.compile(
    r"""
    pedido           # a palavra e um espaço
    #\d+             # o número, como #123
    """,
    re.VERBOSE,
)

teste.acha(padrao, "o pedido #123 saiu", "pedido #123")
teste.nada(padrao, "fiz um pedido", "pedido 123")
