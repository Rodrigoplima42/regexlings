# Exercício 51: Um espaço só
#
# Os próximos exercícios usam o teste.troca. Ele troca tudo o que o padrão
# achar pelo que está em novo, como a re.sub, e mostra como o texto ficou.
#
# Aqui, cada espaço vira um espaço, e nada muda. Faça cada sequência de espaços
# virar um só.

import teste

padrao = r" +"
novo = " "

teste.troca(padrao, novo, "pão   de    queijo", "pão de queijo")
teste.troca(padrao, novo, "já está certo", "já está certo")
