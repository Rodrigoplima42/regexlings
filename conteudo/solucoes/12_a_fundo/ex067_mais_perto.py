# Exercício 67: Do começo mais perto
#
# Uma repetição preguiçosa para no primeiro fim, mas parte do primeiro começo,
# que pode não ser o mais perto. Para não passar por cima de outro começo,
# confira antes de cada símbolo:
#
#   <(?:(?!<).)*>    em "<a <b>", acha "<b>"
#
# Ali está escrito: um símbolo qualquer, desde que ali não comece um < , e isso
# zero ou mais vezes.
#
# Uma gravação falhou e ficou sem o "fim". Ache só a que está completa.

import teste

padrao = r"ini(?:(?!ini).)*fim"

teste.acha(padrao, "ini 1 ... ini 2 saiu fim", "ini 2 saiu fim")
teste.acha(padrao, "ini 3 fim", "ini 3 fim")
