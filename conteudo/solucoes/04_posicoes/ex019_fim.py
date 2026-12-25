# Exercício 19: No fim
#
# O $ é o lugar onde o texto acaba:
#
#   oi$    acha "oi", não acha "oito"
#
# Ache a extensão dos arquivos que são mesmo .jpg.

import teste

padrao = r"\.jpg$"

teste.acha(padrao, "praia.jpg", ".jpg")
teste.nada(padrao, "praia.jpg.exe", "praia.png")
