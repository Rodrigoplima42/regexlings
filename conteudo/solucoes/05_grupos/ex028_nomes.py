# Exercício 28: Pedaços com nome
#
# Com muitos grupos, contar qual é qual cansa. Dá para dar um nome a cada um:
#
#   (?P<nome>\w+)@    em "ana@casa", guarda "ana" com o nome "nome"
#
# Dê a estes grupos os nomes dia, mes e ano. O teste.nomes confere cada um.

import teste

padrao = r"(?P<dia>\d{2})/(?P<mes>\d{2})/(?P<ano>\d{4})"

teste.nomes(padrao, "entrega em 24/12/2026", dia="24", mes="12", ano="2026")
