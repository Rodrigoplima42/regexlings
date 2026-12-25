# Exercício 34: Cada linha tem um começo
#
# Em um texto de várias linhas, ^ é só o começo do texto, e $ é só o fim. Com
# (?m), de multilinha, eles valem também para cada linha.
#
# No Python, a opção se chama re.MULTILINE.
#
# Ache os itens da lista: as linhas que começam com um traço.

import teste

lista = "- pão\n- leite\ntotal: 2 - ou 3"

padrao = r"(?m)^- \w+"

teste.acha(padrao, lista, "- pão", "- leite")
