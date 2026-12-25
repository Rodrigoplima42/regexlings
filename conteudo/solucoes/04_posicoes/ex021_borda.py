# Exercício 21: A borda da palavra
#
# \b é o lugar entre um símbolo de palavra (\w) e um que não é, ou uma ponta do
# texto. Serve para achar uma palavra inteira:
#
#   \bar\b    acha "ar", não acha "mar" nem "arte"
#
# Ache a palavra sol, e não o pedaço de outra.

import teste

padrao = r"\bsol\b"

teste.acha(padrao, "o sol, o girassol e o solo", "sol")
teste.acha(padrao, "Que sol!", "sol")
