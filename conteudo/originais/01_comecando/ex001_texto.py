# Exercício 1: O padrão mais simples
#
# Uma regex, ou expressão regular, é um padrão que descreve textos. O mais
# simples é o próprio texto que você procura:
#
#   sol    acha "sol", não acha "sal"
#
# Os testes mostram cada texto e marcam embaixo tudo o que o padrão achou. Você
# só precisa mudar o que está entre as aspas do padrão. O r antes delas fica: o
# exercício 22 explica por quê.
#
# Faça o padrão achar "lua".

import teste

padrao = r"sol"

teste.acha(padrao, "a lua e o sol", "lua")
teste.acha(padrao, "lualua", "lua", "lua")
