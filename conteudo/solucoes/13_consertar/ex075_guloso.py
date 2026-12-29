# Exercício 75: Dois na mesma linha
#
# Este padrão lê configurações como cor="azul". Funcionou enquanto havia uma
# por linha. No dia em que vieram duas, ele se perdeu.
#
# Veja nas marcas até onde ele foi e conserte.

import teste

padrao = r'(\w+)="([^"]*)"'

teste.grupos(padrao, 'cor="azul"', ("cor", "azul"))
teste.grupos(padrao, 'cor="azul" nome="Zé Lima"', ("cor", "azul"), ("nome", "Zé Lima"))
teste.grupos(padrao, 'nome=""', ("nome", ""))
