# Exercício 46: Como cada um escreve
#
# Ninguém escreve telefone do mesmo jeito: com ou sem parênteses, com ou sem
# espaço, com ou sem traço. Cada parte que pode faltar leva um ? .
#
# Ache os três telefones. O 9 a mais dos celulares também é opcional.

import teste

padrao = r"\(?\d{2}\)? ?9?\d{4}-?\d{4}"

teste.acha(padrao, "casa: (98) 3200-0000", "(98) 3200-0000")
teste.acha(padrao, "celular: 98 90000-1234", "98 90000-1234")
teste.acha(padrao, "recado: 98900001234", "98900001234")
teste.nada(padrao, "ramal 3200")
