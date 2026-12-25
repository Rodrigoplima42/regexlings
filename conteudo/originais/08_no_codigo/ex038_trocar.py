# Exercício 38: Achar e trocar
#
# re.sub troca tudo o que o padrão achar. No texto novo, \1 é o que o primeiro
# grupo guardou, \2 é o segundo, e assim por diante:
#
#   re.sub(r"(\w+)@(\w+)", r"\2: \1", "ana@casa")    dá "casa: ana"
#
# Passe as datas do formato 24/12/2026 para 2026-12-24.

import re

import teste

texto = "de 24/12/2026 a 02/01/2027"

novo = re.sub(r"(\d{2})/(\d{2})/(\d{4})", r"\1-\2-\3", texto)

teste.igual(novo, "de 2026-12-24 a 2027-01-02")
