# Exercício 62: Pôr os pontos
#
# Um padrão pode achar só um lugar, sem levar nada. Trocar esse vazio é enfiar
# um texto ali:
#
#   (?<=a)(?=b)    em "ab", acha o lugar entre as duas letras
#
# Este padrão acha os lugares que têm, até o fim do número, grupos completos de
# três algarismos. Só que o começo de 123456 também é assim. Exija que haja um
# algarismo antes.

import teste

padrao = r"(?<=\d)(?=(?:\d{3})+\b)"
novo = "."

teste.troca(padrao, novo, "são 1234567 pessoas", "são 1.234.567 pessoas")
teste.troca(padrao, novo, "de 123456 a 99", "de 123.456 a 99")
