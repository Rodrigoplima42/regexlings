# Exercício 100: Projeto: tudo junto
#
# Chegou a hora de juntar as peças. A função converte limpa o texto, troca os
# títulos, as listas e o que há dentro das linhas, e no fim põe os parágrafos.
#
# A re.escape protege padrões. A html.escape protege páginas: ela troca < por
# &lt;, para que ninguém escreva HTML escondido no meio do texto.
#
# Faltam três padrões, e você já escreveu dois deles. O terceiro acha as linhas
# que são parágrafos: as que não estão vazias nem começam com < . Resolva um
# por vez, e veja o resultado mudar.

import html
import re

import teste

TITULO = r"(?m)^(#{1,6}) (.+)$"
LINK = r"\[([^\]]+)\]\(([^)]+)\)"
PARAGRAFO = r"(?m)^(?!<)(.+)$"

LISTA = r"(?m)(?:^- .+\n)+"
DESTAQUE = r"`(?P<codigo>[^`]+)`|\*\*(?P<forte>.+?)\*\*"


def titulo(achado):
    nivel = len(achado[1])
    return f"<h{nivel}>{achado[2]}</h{nivel}>"


def lista(achado):
    itens = re.sub(r"(?m)^- (.+)$", r"<li>\1</li>", achado[0].rstrip("\n"))
    return f"<ul>\n{itens}\n</ul>\n"


def destaque(achado):
    if achado["codigo"] is not None:
        return f"<code>{achado['codigo']}</code>"
    return f"<strong>{achado['forte']}</strong>"


def converte(texto):
    texto = html.escape(texto, quote=False)
    texto = re.sub(TITULO, titulo, texto)
    texto = re.sub(LISTA, lista, texto)
    texto = re.sub(PARAGRAFO, r"<p>\1</p>", texto)
    texto = re.sub(DESTAQUE, destaque, texto)
    return re.sub(LINK, r'<a href="\2">\1</a>', texto)


teste.igual(converte("# Pão\n## Massa"), "<h1>Pão</h1>\n<h2>Massa</h2>")
teste.igual(converte("[a](/a) e [b](/b)"), '<p><a href="/a">a</a> e <a href="/b">b</a></p>')
teste.igual(converte("um\n\n**dois**"), "<p>um</p>\n\n<p><strong>dois</strong></p>")
teste.igual(converte("- `a*b`\n- c\n"), "<ul>\n<li><code>a*b</code></li>\n<li>c</li>\n</ul>\n")
teste.igual(converte("1 < 2 <b>"), "<p>1 &lt; 2 &lt;b&gt;</p>")
