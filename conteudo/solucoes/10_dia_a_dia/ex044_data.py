# Exercício 44: Dia e mês
#
# Com três casos, dá para descrever os dias, de 01 a 31. Essa parte já está
# pronta. Falta o mês, que ainda aceita 00 e 13.
#
# Um 30/02 vai continuar passando, e tudo bem: saber quantos dias tem cada mês
# é trabalho para um programa, e não para um padrão.

import teste

padrao = r"\b(?:0[1-9]|[12]\d|3[01])/(?:0[1-9]|1[0-2])\b"

teste.acha(padrao, "01/01, 09/10 e 31/12", "01/01", "09/10", "31/12")
teste.nada(padrao, "15/13", "15/00", "00/05", "32/05", "10/20")
