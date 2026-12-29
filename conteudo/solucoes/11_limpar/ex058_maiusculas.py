# Exercício 58: Maria da Silva
#
# Esta função troca cada letra pela maiúscula dela, e o padrão escolhe quais: a
# primeira de cada palavra. Só que, em um nome, "da", "de" e "do" continuam
# minúsculas.
#
# Uma condição pode recusar uma palavra logo no começo dela:
#
#   \b(?!sem\b)\w+    em "sem sal", acha só "sal"
#
# Mude o padrão para pular essas três palavras.

import teste


def maiuscula(achado):
    return achado[0].upper()


padrao = r"\b(?!d[aeo]\b)[a-zà-ú]"

teste.troca(padrao, maiuscula, "maria da silva", "Maria da Silva")
teste.troca(padrao, maiuscula, "davi de sá do vale", "Davi de Sá do Vale")
