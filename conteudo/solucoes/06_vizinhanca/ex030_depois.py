# Exercício 30: Só se vier depois
#
# (?=...) espia o que vem a seguir sem levar junto. É uma condição, e não um
# pedaço do resultado. No texto "uva-passa e uva":
#
#   \w+(?=-)    acha só "uva", a primeira, porque só ela tem um traço depois
#
# Ache a distância em km, mas só o número.

import teste

padrao = r"\d+(?= km)"

teste.acha(padrao, "10 kg por 42 km", "42")
teste.nada(padrao, "15 m")
