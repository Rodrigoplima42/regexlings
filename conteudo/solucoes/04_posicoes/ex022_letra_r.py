# Exercício 22: Para que serve o r
#
# A barra invertida também tem um papel nos textos do Python: "\n" é um fim de
# linha, e "\b" é o caractere de apagar, que não aparece na tela.
#
# Com um r antes das aspas (de raw, cru), o Python não mexe em nada, e a barra
# chega inteira à regex. Por isso todo padrão se escreve com r.
#
# Este padrão foi escrito sem ele. Conserte.

import teste

padrao = r"\bpaz\b"

teste.acha(padrao, "paz para quem é capaz", "paz")
teste.nada(padrao, "rapaz")
