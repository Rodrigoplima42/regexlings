# Exercício 43: Até 23:59
#
# A regex não sabe contar: para ela, 23 é um 2 seguido de um 3. Para dizer "até
# 23", separe os casos pelo primeiro algarismo. Um mês, por exemplo, vai de 01
# a 12:
#
#   ^(?:0[1-9]|1[0-2])$    acha "07" e "12", não acha "00" nem "13"
#
# Ache só os horários que existem, de 00:00 a 23:59.

import teste

padrao = r"\b(?:[01]\d|2[0-3]):[0-5]\d\b"

teste.acha(padrao, "das 00:00 às 09:30 e das 19:05 às 23:59", "00:00", "09:30", "19:05", "23:59")
teste.nada(padrao, "24:00", "29:15", "12:60")
