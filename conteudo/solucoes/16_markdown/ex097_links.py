# Exercício 97: Projeto: os links
#
# Um link em Markdown tem o texto entre colchetes e o endereço entre
# parênteses, colados:
#
#   [a loja](https://example.com)
#
# Em HTML, o endereço vem antes. Este padrão funciona com um link por linha e
# se perde com dois. Conserte, dizendo o que cada parte não pode ter.

import teste

padrao = r"\[([^\]]+)\]\(([^)]+)\)"
novo = r'<a href="\2">\1</a>'

teste.troca(padrao, novo, "veja [a loja](/loja)", 'veja <a href="/loja">a loja</a>')
teste.troca(padrao, novo, "[um](/1) ou [dois](/2)", '<a href="/1">um</a> ou <a href="/2">dois</a>')
teste.troca(padrao, novo, "[nota] e (aparte)", "[nota] e (aparte)")
