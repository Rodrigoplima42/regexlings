"""Colore os exemplos da teoria: os de regex, linha a linha, e os de Python, como um editor faria."""

import keyword
import re

from terminal import amarelo, apagado, ciano, magenta, verde

# Um exemplo de regex tem uma linha para o padrão, uma ou mais para o texto e uma para o que foi achado.
ROTULO = re.compile(r"(?P<rotulo> +(?:padrão|texto|acha|guarda|troca por|vira) +)(?P<resto>.*)")

# A ordem importa: dentro dos colchetes ou depois de uma barra, nada mais é especial.
PARTES_REGEX = re.compile(
    r"""
    (?P<classe>\[\^?\]?(?:\\.|[^\]\\])*\]|\\.|\.)
    |(?P<grupo>\(\?(?:P<\w+>|P=\w+|<?[=!]|:|>|[a-z]+\)|[a-z]+:)|[()|^$])
    |(?P<repeticao>(?:[*+?]|\{\d*,?\d*\})[?+]?)
    """,
    re.VERBOSE,
)
CORES_REGEX = {"classe": ciano, "grupo": magenta, "repeticao": amarelo}

PARTES_PYTHON = re.compile(
    r"""
    (?P<texto>[fr]?(?:"(?:\\.|[^"\\\n])*"|'(?:\\.|[^'\\\n])*'))
    |(?P<comentario>(?:\#|//[ ]).*)
    |(?P<palavra>\b(?:PALAVRAS)\b)
    |(?P<tipo>\b[A-Z]\w*)
    |(?P<numero>\b\d[\d_]*(?:\.\d+)?\b)
    """.replace("PALAVRAS", "|".join(keyword.kwlist)),
    re.VERBOSE,
)
CORES_PYTHON = {"texto": amarelo, "comentario": verde, "palavra": magenta, "tipo": ciano, "numero": amarelo}


def _no_terminal(parte):
    """Em um comando, só os textos entre aspas ganham cor."""
    return amarelo(parte[0]) if parte.lastgroup == "texto" else parte[0]


def colorir(linha):
    exemplo = ROTULO.fullmatch(linha)
    if linha.startswith("    $ "):
        return apagado("    $ ") + PARTES_PYTHON.sub(_no_terminal, linha.removeprefix("    $ "))
    if not exemplo:
        return PARTES_PYTHON.sub(lambda parte: CORES_PYTHON[parte.lastgroup](parte[0]), linha)
    rotulo, resto = exemplo["rotulo"], exemplo["resto"]
    if rotulo.strip() == "padrão":
        resto = PARTES_REGEX.sub(lambda parte: CORES_REGEX[parte.lastgroup](parte[0]), resto)
    elif rotulo.strip() != "texto":
        resto = verde(resto)
    return apagado(rotulo) + resto
