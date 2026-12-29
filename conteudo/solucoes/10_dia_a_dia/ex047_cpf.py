# Exercício 47: Ou todos, ou nenhum
#
# Um CPF pode vir com os dois pontos ou sem nenhum. Se cada ponto for opcional
# por conta própria, passa também o que tem um só.
#
# Um grupo pode guardar o que apareceu, mesmo que seja nada, e o \1 cobra o
# mesmo depois:
#
#   ^\d(-?)\d\1\d$    acha "1-2-3" e "123", não acha "1-23"
#
# Faça o segundo ponto ser igual ao primeiro.

import teste

padrao = r"\b\d{3}(\.?)\d{3}\1\d{3}-?\d{2}\b"

teste.acha(padrao, "CPF 123.456.789-00", "123.456.789-00")
teste.acha(padrao, "CPF 12345678900", "12345678900")
teste.nada(padrao, "123.456789-00", "123456.789-00")
