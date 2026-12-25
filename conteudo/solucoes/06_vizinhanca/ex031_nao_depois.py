# Exercício 31: Só se não vier depois
#
# Com ! no lugar do = , a condição é a contrária: aquilo não pode vir a seguir.
#
#   \bpão\b(?! de)    em "pão de mel e pão", acha só o segundo "pão"
#
# Ache "real" quando não for o começo de "realmente".

import teste

padrao = r"real(?!mente)"

teste.acha(padrao, "o real caiu", "real")
teste.acha(padrao, "realmente, é uma família real", "real")
teste.nada(padrao, "realmente")
