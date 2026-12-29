# Exercício 72: O que um aceita e o outro não
#
# Dois padrões podem parecer iguais e não ser. Para achar a diferença, procure
# um texto em que eles discordem.
#
#   ^\d+$      acha "7", não acha ""
#   ^\d*$      acha "7" e ""
#
# Os dois padrões abaixo aceitam "10-20". Escreva um texto que o largo aceite e
# o exato recuse.

import teste

exato = r"^\d+-\d+$"
largo = r"^[\d-]+$"

texto = "10-20-30"

teste.acha(largo, texto, texto)
teste.nada(exato, texto)
