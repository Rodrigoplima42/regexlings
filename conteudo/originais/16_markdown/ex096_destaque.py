# Exercício 96: Projeto: forte e itálico
#
# Dois asteriscos de cada lado deixam o texto forte, e um só, em itálico. São
# duas trocas, uma depois da outra. A ordem importa: a do itálico não pode
# comer os asteriscos da outra.
#
# Conserte a lista de trocas. Cada item dela tem um padrão e o texto novo.

import re

import teste

trocas = [
    (r"\*(.+?)\*", r"<em>\1</em>"),
    (r"\*\*(.+?)\*\*", r"<strong>\1</strong>"),
]


def destacar(texto):
    for padrao, novo in trocas:
        texto = re.sub(padrao, novo, texto)
    return texto


teste.igual(destacar("um *leve* toque"), "um <em>leve</em> toque")
teste.igual(destacar("um **forte** abraço"), "um <strong>forte</strong> abraço")
teste.igual(destacar("**a** e *b*"), "<strong>a</strong> e <em>b</em>")
