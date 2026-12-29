# Exercício 74: O endereço falso
#
# Um programa só abre páginas da própria loja e confere o começo do endereço
# com este padrão. Um golpista passou por ele de dois jeitos: com outro símbolo
# no lugar de um ponto e com um endereço que só começa igual.
#
# Conserte os dois. Depois do nome da loja só pode vir uma barra ou o fim:
#
#   ^sim(?:!|$)    acha "sim!" e "sim", não acha "simples"

import teste

padrao = r"^https://loja\.example\.com(?:/|$)"

teste.acha(padrao, "https://loja.example.com", "https://loja.example.com")
teste.acha(padrao, "https://loja.example.com/mapa", "https://loja.example.com/")
teste.nada(padrao, "https://lojaXexample.com/", "https://loja.example.com.golpe.example/")
