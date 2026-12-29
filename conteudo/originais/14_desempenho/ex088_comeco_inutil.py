# Exercício 88: O começo que não serve para nada
#
# A busca já percorre o texto inteiro. Um .* no começo do padrão manda
# percorrer tudo a partir de cada lugar, e em uma linha comprida isso custa
# caro.
#
# Comece pelo que é certo: um pedaço que quase nunca aparece faz a regex
# descartar os outros lugares na hora.
#
# Guarde o número do erro, sem travar na linha de 200 mil símbolos.

import teste

padrao = r".*erro (\d+)"

teste.grupos(padrao, "08:15 disco: erro 17", ("17",))
teste.nada(padrao, "x" * 200000)
