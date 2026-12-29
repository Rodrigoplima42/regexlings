# Exercício 50: Só no começo da palavra
#
# Em uma rede social, @ana chama alguém e #praia marca um assunto. Mas o @
# também está no meio dos e-mails, e o # no meio de outras coisas.
#
# O \b não ajuda aqui, porque @ e # não são \w. O que se quer dizer é "antes
# disto não há nada grudado", ou seja, não há um \S :
#
#   (?<!\S)-\w+    acha "-v", não acha "a-v"
#
# Ache as menções e os assuntos.

import teste

padrao = r"(?<!\S)[@#]\w+"

teste.acha(padrao, "@ana olha o mar #praia #verão2026", "@ana", "#praia", "#verão2026")
teste.nada(padrao, "bia@example.com", "sala 3#fundos")
