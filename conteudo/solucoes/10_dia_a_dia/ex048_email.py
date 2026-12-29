# Exercício 48: Um e-mail razoável
#
# Antes do @ podem vir pontos, traços e o + . Depois dele vem um nome e, uma ou
# mais vezes, um ponto com outro nome.
#
#   \w+(?:\.\w+)+    acha "a.b" e "a.b.c", não acha "a"
#
# Não tente ir além disso: o endereço só está certo mesmo se a mensagem chegar.
#
# Ache os e-mails inteiros.

import teste

padrao = r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+"

teste.acha(padrao, "escreva para ana.lima@example.com", "ana.lima@example.com")
teste.acha(padrao, "bia+loja@mail.example.com, urgente", "bia+loja@mail.example.com")
teste.acha(padrao, "leo@minha-casa.example", "leo@minha-casa.example")
teste.nada(padrao, "ana@casa", "@ana.lima")
