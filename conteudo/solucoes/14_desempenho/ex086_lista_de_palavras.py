# Exercício 86: Um padrão feito pelo programa
#
# Para achar muitas palavras, é mais rápido procurar todas de uma vez, com |
# entre elas, do que uma por uma. O "|".join(lista) monta esse padrão.
#
# Só que as palavras podem ter símbolos especiais. A re.escape põe as barras:
#
#   re.escape("a.b")    é "a\.b"
#
# Use-a em cada palavra. O map(funcao, lista) aplica uma função a todas.

import re

import teste

linguagens = ["c++", "c#", ".net"]

padrao = "|".join(map(re.escape, linguagens))

teste.acha(padrao, "sei c++ e c#", "c++", "c#")
teste.acha(padrao, "e um pouco de .net na internet", ".net")
