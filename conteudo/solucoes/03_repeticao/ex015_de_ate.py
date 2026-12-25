# Exercício 15: De tanto a tanto
#
# As chaves também aceitam um mínimo e um máximo, sem espaço depois da vírgula.
# Sem o segundo número, não há máximo:
#
#   a{2,4}    acha "aa" e "aaaa", não acha "a"
#   a{2,}     acha "aa" e "aaaaaaaa", não acha "a"
#
# Uma risada tem três k ou mais. Ache cada uma inteira.

import teste

padrao = r"k{3,}"

teste.acha(padrao, "kkk que bom kkkkkkk", "kkk", "kkkkkkk")
teste.nada(padrao, "kk")
