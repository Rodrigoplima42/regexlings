# Exercício 61: Várias exigências
#
# Cada (?=...) confere uma coisa e volta para o mesmo lugar. Pondo várias no
# começo, todas precisam valer ao mesmo tempo:
#
#   ^(?=.*a)(?=.*b).+$    acha "xbya", não acha "xaya"
#
# O apelido de um jogo tem de 6 a 12 símbolos \w, com pelo menos uma letra
# minúscula e pelo menos um algarismo. O tamanho já está certo.

import teste

padrao = r"^(?=.*[a-z])(?=.*\d)\w{6,12}$"

teste.acha(padrao, "raposa7", "raposa7")
teste.acha(padrao, "99gatos", "99gatos")
teste.nada(padrao, "raposa", "20262026", "ra7", "raposa 7")
