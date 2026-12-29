# Exercício 94: O $1 dos outros
#
# Em JavaScript, em PHP e na busca de editores como o VS Code, o primeiro grupo
# é $1 no texto novo. No Python e no sed, é \1.
#
# A troca abaixo funcionou no editor, com $2 e $1, e não funciona aqui. Passe-a
# para o Python. O R$ do fim é um cifrão de verdade, e continua como está.

import teste

padrao = r"(\w+): (\d+)"
novo = r"\2 \1 a R$"

teste.troca(padrao, novo, "pão: 3", "3 pão a R$")
teste.troca(padrao, novo, "mel: 1", "1 mel a R$")
