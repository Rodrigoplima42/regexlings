# Exercício 95: Projeto: os títulos
#
# Markdown é o jeito de escrever dos arquivos README: # Título, **forte**, e
# assim por diante. Os seis últimos exercícios montam um programa que o
# transforma em HTML, a linguagem das páginas da internet.
#
# Um título é uma linha que começa com # . Quanto mais # , menor o título: um
# vira <h1>, dois viram <h2>, e vai até seis. A função já sabe fazer isso.
#
# Conserte o padrão: ele só aceita um # .

import teste


def titulo(achado):
    nivel = len(achado[1])
    return f"<h{nivel}>{achado[2]}</h{nivel}>"


padrao = r"(?m)^(#{1,6}) (.+)$"

teste.troca(padrao, titulo, "# Pão\n## Massa\ncom fermento", "<h1>Pão</h1>\n<h2>Massa</h2>\ncom fermento")
teste.troca(padrao, titulo, "###### Fim", "<h6>Fim</h6>")
teste.troca(padrao, titulo, "####### sete", "####### sete")
teste.troca(padrao, titulo, "#praia", "#praia")
