# Exercício 80: A partir da descrição
#
# Agora o contrário: há uma descrição, e o padrão é por sua conta.
#
# O código de uma encomenda tem duas letras maiúsculas, nove algarismos e, no
# fim, as duas letras maiúsculas do país. Ele aparece no meio de frases, mas
# não pode estar grudado em outras letras ou números.

import teste

padrao = r"\b[A-Z]{2}\d{9}[A-Z]{2}\b"

teste.acha(padrao, "a encomenda LX123456789BR chegou", "LX123456789BR")
teste.acha(padrao, "RR000111222PT, AA987654321BR", "RR000111222PT", "AA987654321BR")
teste.nada(padrao, "LX12345678BR", "lx123456789br", "XLX123456789BR", "LX123456789BRA")
