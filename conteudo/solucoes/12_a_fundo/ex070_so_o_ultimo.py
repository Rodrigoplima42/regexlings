# Exercício 70: O grupo só lembra do último
#
# Um grupo dentro de uma repetição é regravado a cada volta. No fim, só sobra o
# último:
#
#   (?:(\w) ?)+    em "a b c", guarda só "c"
#
# Para ter todos, use dois passos: a re.search guarda a lista inteira em um
# grupo, e a re.findall separa o que há nele.
#
# Faça a função devolver todas as notas, sem o número da turma.

import re

import teste


def notas(texto):
    achado = re.search(r"notas: ([\d, ]+)", texto)
    return re.findall(r"\d+", achado[1])


teste.igual(notas("turma 3, notas: 7, 8, 10"), ["7", "8", "10"])
teste.igual(notas("turma 12, notas: 9"), ["9"])
