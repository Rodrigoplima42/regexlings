# Exercício 39: O padrão que não termina
#
# Uma repetição dentro de outra, como (a+)+ , pode dividir o mesmo texto de
# muitas maneiras. Quando ele não serve, a regex tenta todas antes de desistir,
# e cada letra a mais dobra o trabalho.
#
# A saída é escrever de um jeito em que só haja uma maneira de dividir. Aqui,
# um espaço obrigatório entre as palavras resolve: primeiro uma palavra, depois
# zero ou mais vezes um espaço e outra palavra.

import teste

padrao = r"^\w+( \w+)*$"

teste.acha(padrao, "só palavras", "só palavras")
teste.nada(padrao, "esta frase termina com uma exclamação!")
