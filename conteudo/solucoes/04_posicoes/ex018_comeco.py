# Exercício 18: No começo
#
# O ^ fora dos colchetes não vale por um símbolo, e sim por um lugar: o começo
# do texto.
#
#   ^oi    acha "oi", não acha "foi"
#
# Em um e-mail, o assunto de uma resposta começa com "Re:". Ache só esse, e não
# o que aparece no meio.

import teste

padrao = r"^Re:"

teste.acha(padrao, "Re: reunião de sexta", "Re:")
teste.acha(padrao, "Re: Re: férias", "Re:")
teste.nada(padrao, "Dúvida sobre o Re: antigo")
