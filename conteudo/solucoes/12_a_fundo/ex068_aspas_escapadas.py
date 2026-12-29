# Exercício 68: Aspas dentro das aspas
#
# Em muitas linguagens, uma aspa dentro de um texto leva uma barra: "ele
# \"foi\"". Então a barra e o símbolo depois dela andam juntos, e o resto é
# tudo o que não é aspa nem barra:
#
#   '(?:[^'\\]|\\.)*'    em 'd\'água', acha tudo
#
# Uma barra de verdade se escreve \\ no padrão. Ache cada texto inteiro.

import teste

padrao = r'"(?:[^"\\]|\\.)*"'

teste.acha(padrao, r'nome: "Zé \"Bala\" Reis"', r'"Zé \"Bala\" Reis"')
teste.acha(padrao, r'"um" e "dois"', '"um"', '"dois"')
