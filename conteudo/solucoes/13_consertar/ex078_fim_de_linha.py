# Exercício 78: Um fim de linha escondido
#
# Um programa confere o código digitado com este padrão. Mesmo assim, entrou no
# sistema um código com um fim de linha grudado, e uma busca por ele nunca mais
# achou nada.
#
# No Python, o $ aceita também o lugar logo antes de um fim de linha no fim do
# texto. O \Z é o fim de verdade, sem essa tolerância.

import teste

padrao = r"^[A-Z]{2}\d{4}\Z"

teste.acha(padrao, "BR2026", "BR2026")
teste.nada(padrao, "BR2026\n", "BR20267")
