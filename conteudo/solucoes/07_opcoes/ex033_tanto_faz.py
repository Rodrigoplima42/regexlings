# Exercício 33: Tanto faz maiúscula
#
# Com (?i) no começo, a regex não diferencia maiúsculas de minúsculas:
#
#   (?i)oi    acha "oi", "Oi" e "OI"
#
# No Python, a mesma opção pode ir fora do padrão: re.compile(r"oi",
# re.IGNORECASE). Ache o país, escrito de qualquer jeito.

import teste

padrao = r"(?i)brasil"

teste.acha(padrao, "Brasil, BRASIL e brasil", "Brasil", "BRASIL", "brasil")
