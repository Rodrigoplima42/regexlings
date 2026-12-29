# Exercício 87: Metade regex, metade Python
#
# Dá para escrever um padrão que só aceite números de 0 a 255. Ele fica grande
# e difícil de ler. É melhor dividir o trabalho: a regex confere a forma e
# guarda as partes, e o Python confere os valores.
#
# O achado.groups() devolve os quatro números, como textos. Falta dizer que
# cada um vai até 255:
#
#   all(int(n) < 5 for n in ("1", "9"))    é False

import re

import teste


def ip_valido(texto):
    achado = re.fullmatch(r"(\d{1,3})\.(\d{1,3})\.(\d{1,3})\.(\d{1,3})", texto)
    if achado is None:
        return False
    return all(int(n) <= 255 for n in achado.groups())


teste.igual(ip_valido("192.168.0.10"), True)
teste.igual(ip_valido("300.1.2.3"), False)
teste.igual(ip_valido("10.0.0.256"), False)
teste.igual(ip_valido("10.0.0"), False)
