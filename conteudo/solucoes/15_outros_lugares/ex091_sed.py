# Exercício 91: O sed troca
#
# O sed é a re.sub do terminal. O comando s/isto/aquilo/ troca o que o padrão
# acha, uma linha de cada vez. O -E vale como no grep, e \1 é o primeiro grupo:
#
#   echo 'a-b' | sed -E 's/(a)-(b)/\2-\1/'    mostra b-a
#
# Só que ele troca apenas o primeiro de cada linha. Para trocar todos, ponha um
# g, de global, depois da última barra.
#
# Faça todos os pontos e vírgulas virarem vírgulas.

import teste

tabela = """\
nome;idade;cidade
ana;27;recife
"""

comando = r"sed -E 's/;/,/g' tabela.csv"

teste.terminal(comando, {"tabela.csv": tabela}, "nome,idade,cidade", "ana,27,recife")
