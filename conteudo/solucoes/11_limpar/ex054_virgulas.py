# Exercício 54: A vírgula no lugar
#
# Depois da vírgula vai um espaço, e antes dela, nenhum. Para acertar os dois
# lados, o padrão precisa levar junto os espaços em volta, haja ou não haja.
#
# Do jeito que está, os espaços que já existiam continuam lá.

import teste

padrao = r"\s*,\s*"
novo = ", "

teste.troca(padrao, novo, "pão,leite ,café , mel", "pão, leite, café, mel")
teste.troca(padrao, novo, "um,  dois", "um, dois")
