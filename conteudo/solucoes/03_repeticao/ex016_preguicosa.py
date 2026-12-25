# Exercício 16: O máximo ou o mínimo
#
# Uma repetição é gulosa: pega o máximo que consegue. Com um ? depois dela,
# vira preguiçosa e pega o mínimo. No texto "(um) e (dois)":
#
#   \(.+\)     acha tudo, do primeiro ( ao último )
#   \(.+?\)    acha "(um)" e "(dois)"
#
# Ache cada etiqueta separada.

import teste

padrao = r"<.+?>"

teste.acha(padrao, "<b>oi</b>", "<b>", "</b>")
teste.acha(padrao, "use <i> ou <u>", "<i>", "<u>")
