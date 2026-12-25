# Exercício 25: Repetir um pedaço
#
# Uma repetição só vale para o símbolo que vem antes dela. Com parênteses, vale
# para o pedaço todo:
#
#   ha+      acha "haaa", não acha "a"
#   (ha)+    acha "ha" e "hahaha", não acha "a"
#
# Um endereço IP é um número seguido de três pedaços iguais, cada um com um
# ponto e outro número. Ache o endereço.

import teste

padrao = r"\d+(\.\d+){3}"

teste.acha(padrao, "servidor em 192.168.0.10", "192.168.0.10")
teste.nada(padrao, "versão 3.15.3")
