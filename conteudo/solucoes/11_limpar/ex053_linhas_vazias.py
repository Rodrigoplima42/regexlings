# Exercício 53: Parágrafos
#
# Um parágrafo é separado do outro por dois fins de linha. Quem escreve às
# vezes aperta Enter mais vezes do que devia.
#
# Este padrão junta todos os fins de linha em um par, e com isso separa até as
# linhas que estavam juntas. Mexa só onde há três ou mais.

import teste

padrao = r"\n{3,}"
novo = "\n\n"

teste.troca(padrao, novo, "um\n\n\n\ndois", "um\n\ndois")
teste.troca(padrao, novo, "rua A\ncasa 2\n\n\nfim", "rua A\ncasa 2\n\nfim")
