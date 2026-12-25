# Exercício 32: Só se vier antes
#
# (?<=...) espia o que vem antes, e (?<!...) exige que aquilo não venha antes.
# No texto "#natal e pascoa":
#
#   (?<=#)\w+    acha só "natal", sem o #
#
# Ache o valor em reais, sem o R$ e sem o espaço.

import teste

padrao = r"(?<=R\$ )\d+"

teste.acha(padrao, "R$ 80 em 4 vezes", "80")
teste.nada(padrao, "80 reais")
