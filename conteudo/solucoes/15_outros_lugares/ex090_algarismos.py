# Exercício 90: Sem \d
#
# O \d veio de outra linguagem, o Perl, e o grep -E não o conhece. Nele, um
# algarismo é [0-9]. O \w, o \s e o \b funcionam no grep dos Linux comuns.
#
# A opção -o, de only, mostra só o que foi achado, e não a linha toda:
#
#   echo 'sala 12' | grep -oE '[a-z]+'    mostra sala
#
# Mostre só os números, um por linha.

import teste

vendas = """\
pão 45
leite 120
sem vendas de café
"""

comando = r"grep -oE '[0-9]+' vendas.txt"

teste.terminal(comando, {"vendas.txt": vendas}, "45", "120")
