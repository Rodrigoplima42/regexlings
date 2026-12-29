# Exercício 83: Sessenta mil espaços
#
# Aqui não há repetição dentro de repetição, e mesmo assim trava. O padrão
# procura espaços no fim. Diante de 60 mil espaços que não estão no fim, a
# regex começa no primeiro, vai até o último e desiste. Aí começa no segundo,
# vai até o último...
#
# Em 2016, um padrão assim tirou do ar o Stack Overflow, o site de perguntas
# mais usado por programadores.
#
# Só vale a pena começar no primeiro espaço da sequência, ou seja, onde não há
# outro espaço antes.

import teste

padrao = r"(?<!\s)\s+$"

teste.acha(padrao, "bom dia   ", "   ")
teste.nada(padrao, "a" + " " * 60000 + "b")
