# Exercício 56: Pelo nome
#
# Se os grupos têm nome, o texto novo pode usá-lo, com \g<nome>. Fica mais
# longo que \1, mas quem lê entende.
#
# Uma lista de presença veio com o sobrenome antes. Ponha o nome primeiro, sem
# a vírgula.

import teste

padrao = r"(?P<sobrenome>\w+), (?P<nome>\w+)"
novo = r"\g<nome> \g<sobrenome>"

teste.troca(padrao, novo, "Lima, Ana", "Ana Lima")
teste.troca(padrao, novo, "Reis, Caio; Souza, Bia", "Caio Reis; Bia Souza")
