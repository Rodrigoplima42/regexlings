# Exercício 55: Esconder uma parte
#
# Para mostrar um CPF sem entregá-lo, esconde-se o começo e o fim. O que fica
# precisa ser guardado em um grupo e devolvido com \1 no texto novo:
#
#   (\w)\w*    em "ana", guarda "a"
#
# Neste, o padrão já acha o CPF. Falta guardar o meio, de ponto a traço, sem
# guardar o traço.

import teste

padrao = r"\d{3}(\.\d{3}\.\d{3})-\d{2}"
novo = r"***\1-**"

teste.troca(padrao, novo, "CPF 123.456.789-00 confere", "CPF ***.456.789-** confere")
