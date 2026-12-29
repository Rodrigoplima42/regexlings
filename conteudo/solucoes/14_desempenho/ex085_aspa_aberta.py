# Exercício 85: A aspa que não fechou
#
# Este padrão acha textos entre aspas que podem ter \" no meio. Ele junta os
# símbolos comuns com um + , dentro de um grupo que se repete com * . É uma
# repetição dentro de outra, e trava quando a aspa não fecha.
#
# O + ali dentro é bom, porque anda depressa. Só não pode devolver o que pegou:
#
#   ^(?:a++|b)*$    acha "aabaa", não acha "aac"

import teste

padrao = r'"(?:[^"\\]++|\\.)*"'

teste.acha(padrao, r'diga "oi \"Zé\"" já', r'"oi \"Zé\""')
teste.nada(padrao, '"era uma vez um texto que alguém esqueceu de fechar')
