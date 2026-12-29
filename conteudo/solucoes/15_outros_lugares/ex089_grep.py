# Exercício 89: O grep
#
# O grep mostra as linhas de um arquivo em que o padrão foi achado. Estes
# exercícios rodam o grep e o sed de verdade, que quase todo Linux tem.
#
# Por ser muito antigo, o grep tem um dialeto próprio. Nele, + ? | ( ) e { }
# são símbolos comuns, a não ser com a opção -E, de estendido:
#
#   grep 'a+' x.txt       procura um a seguido de um +
#   grep -E 'a+' x.txt    procura um a ou mais
#
# Faça este comando mostrar as linhas com pão ou com leite.

import teste

lista = """\
pão francês
café
leite em pó
"""

comando = r"grep -E 'pão|leite' lista.txt"

teste.terminal(comando, {"lista.txt": lista}, "pão francês", "leite em pó")
