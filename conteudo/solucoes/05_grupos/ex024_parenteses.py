# Exercício 24: Até onde vai o ou
#
# A barra em pé divide o padrão inteiro. Os parênteses dizem até onde ela vai:
#
#   bom|boa noite      acha "bom" e "boa noite", não acha "noite"
#   (bom|boa) noite    acha "boa noite" e "bom noite", não acha "bom"
#
# Ache o tratamento e o nome, seja Sr. ou Sra.

import teste

padrao = r"(Sr|Sra)\. Lima"

teste.acha(padrao, "o Sr. Lima e a Sra. Lima", "Sr. Lima", "Sra. Lima")
teste.nada(padrao, "Sr. Reis")
