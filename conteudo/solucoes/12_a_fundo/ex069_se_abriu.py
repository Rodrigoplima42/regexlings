# Exercício 69: Se abriu, tem que fechar
#
# (?(1)x) quer dizer: se o grupo 1 achou algo, aqui tem de vir x; se não, não
# vem nada. O grupo 1 precisa ser o que é opcional por inteiro:
#
#   ^(<)?a(?(1)>)$    acha "a" e "<a>", não acha "<a" nem "a>"
#
# O código da cidade pode vir com parênteses ou sem, mas não com um só.

import teste

padrao = r"^(\()?\d{2}(?(1)\))$"

teste.acha(padrao, "98", "98")
teste.acha(padrao, "(98)", "(98)")
teste.nada(padrao, "(98", "98)")
