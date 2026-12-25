# Exercício 13: Zero ou mais
#
# O * repete o que vem logo antes dele, zero vezes ou mais:
#
#   go*l    acha "gl", "gol" e "goool"
#
# No terminal, *.txt quer dizer "qualquer nome com .txt no fim". Em uma regex,
# o * não é um nome qualquer: ele precisa de algo antes para repetir.
#
# Ache os arquivos .txt. O nome é feito de \w e pode até estar vazio.

import teste

padrao = r"\w*\.txt"

teste.acha(padrao, "notas.txt e .txt", "notas.txt", ".txt")
teste.nada(padrao, "notas-txt")
