# Exercício 81: Duas maneiras de ler
#
# Se duas alternativas aceitam o mesmo pedaço, a regex tem duas maneiras de ler
# cada parte do texto. Quando o fim não serve, ela tenta todas as combinações,
# e elas dobram ou quase a cada passo:
#
#   ^(?:ab|a|b)+$    lê "ab" de duas maneiras: ab, ou a e depois b
#
# Este padrão aceita risadas feitas de k e de rs, e trava com uma que termina
# em exclamação. Deixe uma maneira só de ler cada parte.

import teste

padrao = r"^(?:kk|k|rs)+$"

teste.acha(padrao, "kkkrsrskk", "kkkrsrskk")
teste.nada(padrao, "kkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkkk!")
