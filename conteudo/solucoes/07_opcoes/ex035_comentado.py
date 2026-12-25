# Exercício 35: Um padrão que se explica
#
# Um padrão grande fica difícil de ler. Com a opção re.VERBOSE, os espaços e os
# fins de linha não contam, e o que vem depois de # é comentário. Um espaço de
# verdade precisa de colchetes ou de uma barra: [ ]
#
# A opção vai depois do padrão, em re.compile:
#
#   re.compile(r"...", re.IGNORECASE)
#
# Este padrão de telefone já está certo, mas falta ligar a opção.

import re

import teste

padrao = re.compile(
    r"""
    \(\d{2}\)    # o código da cidade
    [ ]          # um espaço
    9?\d{4}      # a primeira parte, com ou sem o 9
    -\d{4}       # a segunda parte
    """,
    re.VERBOSE,
)

teste.acha(padrao, "ligue (98) 90000-1234", "(98) 90000-1234")
teste.acha(padrao, "fixo: (98) 3200-0000", "(98) 3200-0000")
