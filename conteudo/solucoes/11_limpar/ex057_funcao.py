# Exercício 57: Trocar com uma conta
#
# No lugar do texto novo, pode ir uma função. Ela recebe cada trecho achado e
# devolve o que pôr ali. O achado[0] é o trecho inteiro, e é sempre um texto,
# até quando parece um número:
#
#   "4" * 3    é "444"
#
# A receita é para uma mesa, e são duas. Dobre as quantidades.

import teste


def dobro(achado):
    return str(int(achado[0]) * 2)


teste.troca(r"\d+", dobro, "3 ovos e 250 g de açúcar", "6 ovos e 500 g de açúcar")
