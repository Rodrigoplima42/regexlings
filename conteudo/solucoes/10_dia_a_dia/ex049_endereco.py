# Exercício 49: As partes de um endereço
#
# O endereço de uma página tem http ou https, o nome do site, que vai até a
# primeira barra, e o caminho, que é o resto e pode não existir.
#
#   ^([^:]+):(\d+)?    em "casa:80", guarda "casa" e "80"
#
# Um grupo opcional que não apareceu guarda None. Guarde o site e o caminho.

import teste

padrao = r"https?://([^/\s]+)(/\S*)?"

teste.grupos(padrao, "veja https://example.com/precos/hoje", ("example.com", "/precos/hoje"))
teste.grupos(padrao, "ou http://loja.example/ já", ("loja.example", "/"))
teste.grupos(padrao, "ou https://example.org hoje", ("example.org", None))
