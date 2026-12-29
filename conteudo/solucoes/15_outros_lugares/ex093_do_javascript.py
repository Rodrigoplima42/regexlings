# Exercício 93: Um padrão do JavaScript
#
# No JavaScript, o padrão fica entre barras, e as opções vêm depois da última:
#
#   /oi/i         no Python, é r"(?i)oi"
#   (?<x>\d+)     no Python, é (?P<x>\d+)
#   \/            no Python, a barra comum não precisa de nada antes
#
# Este veio de um site: /^(?<dia>\d+)\/(?<mes>jan|fev|mar)$/i . Alguém o trouxe
# para o Python pela metade. Termine.

import teste

padrao = r"(?i)^(?P<dia>\d+)/(?P<mes>jan|fev|mar)$"

teste.nomes(padrao, "24/fev", dia="24", mes="fev")
teste.nomes(padrao, "3/MAR", dia="3", mes="MAR")
teste.nada(padrao, "24/dez")
