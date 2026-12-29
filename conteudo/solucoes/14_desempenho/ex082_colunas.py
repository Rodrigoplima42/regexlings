# Exercício 82: Colunas com .*
#
# O .* também aceita a vírgula. Então, com cinco deles, a regex pode pôr cada
# divisória em muitos lugares, e em uma linha com vírgulas demais ela tenta
# todos.
#
# Diga o que uma coluna é: tudo o que não é vírgula. Aí só há um jeito de
# dividir.
#
#   ^([^-]*)-([^-]*)$    em "a-b", guarda "a" e "b"
#
# A última coluna já está certa. Conserte as outras cinco.

import teste

padrao = r"^([^,]*),([^,]*),([^,]*),([^,]*),([^,]*),(sim|não)$"

teste.grupos(padrao, "1,Ana,27,Recife,PE,sim", ("1", "Ana", "27", "Recife", "PE", "sim"))
teste.nada(padrao, "a," * 300)
