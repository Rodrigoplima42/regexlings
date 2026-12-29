# Exercício 77: Tudo opcional
#
# Este padrão devia achar números com ou sem casas decimais. Como as três
# partes dele podem faltar, ele também acha o vazio, e até um ponto sozinho.
#
# Decida o que é obrigatório: um número sempre tem algarismos no começo. E o
# ponto só vale se houver algarismos depois.

import teste

padrao = r"\d+(?:\.\d+)?"

teste.acha(padrao, "pesa 3.5 kg e mede 12 cm.", "3.5", "12")
teste.acha(padrao, "são 40.", "40")
teste.nada(padrao, "fim.", "...")
