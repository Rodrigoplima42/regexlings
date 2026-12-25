# Exercício 11: Um ou mais
#
# O + repete o que vem logo antes dele, uma vez ou mais:
#
#   go+l    acha "gol" e "goooool", não acha "gl"
#
# Ache os números, tenham quantos algarismos tiverem.

import teste

padrao = r"\d+"

teste.acha(padrao, "de 7 a 2026", "7", "2026")
teste.nada(padrao, "nenhum")
