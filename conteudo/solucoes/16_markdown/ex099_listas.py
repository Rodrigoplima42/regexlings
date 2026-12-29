# Exercício 99: Projeto: as listas
#
# Uma lista são linhas seguidas que começam com um traço. Em HTML, cada item
# vira <li>, e a lista toda fica dentro de um só <ul>.
#
# Por isso o padrão precisa levar a lista inteira de uma vez. A função cuida
# dos itens dela. Do jeito que está, cada linha vira uma lista.

import re

import teste


def lista(achado):
    itens = re.sub(r"(?m)^- (.+)$", r"<li>\1</li>", achado[0].rstrip("\n"))
    return f"<ul>\n{itens}\n</ul>\n"


padrao = r"(?m)(?:^- .+\n)+"

teste.troca(padrao, lista, "- pão\n- mel\n", "<ul>\n<li>pão</li>\n<li>mel</li>\n</ul>\n")
teste.troca(
    padrao,
    lista,
    "- a\n\nmeio\n- b\n- c\n",
    "<ul>\n<li>a</li>\n</ul>\n\nmeio\n<ul>\n<li>b</li>\n<li>c</li>\n</ul>\n",
)
