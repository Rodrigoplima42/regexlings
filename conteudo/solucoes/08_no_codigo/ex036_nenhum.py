# Exercício 36: Quando não há nada
#
# No Python, re.search procura o primeiro trecho. Se achar, devolve um objeto
# em que [0] é o trecho inteiro, e [1], o primeiro grupo. Se não achar, devolve
# None:
#
#   achado = re.search(r"\d+", "sala 12")
#   achado[0]    é "12"
#
# Usar [0] em None derruba o programa. Faça a função devolver "nenhum" quando
# não houver número.

import re

import teste


def primeiro_numero(texto):
    achado = re.search(r"\d+", texto)
    if achado is None:
        return "nenhum"
    return achado[0]


teste.igual(primeiro_numero("tenho 3 gatos e 12 peixes"), "3")
teste.igual(primeiro_numero("não tenho bicho"), "nenhum")
