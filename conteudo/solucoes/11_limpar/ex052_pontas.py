# Exercício 52: O que sobra nas pontas
#
# Trocar por um texto vazio é apagar. Este padrão apaga os espaços do começo.
# Faça-o apagar também os do fim, sem mexer nos do meio.
#
# O | aceita as duas coisas em um padrão só, e a troca vale para todas as que
# forem achadas:
#
#   ^-|-$    em "-a-b-", acha o primeiro e o último traço

import teste

padrao = r"^\s+|\s+$"
novo = ""

teste.troca(padrao, novo, "   bom dia  ", "bom dia")
teste.troca(padrao, novo, "boa noite ", "boa noite")
