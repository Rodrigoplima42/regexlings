# Exercício 42: Dois formatos
#
# As placas de carro do Brasil têm dois formatos: o antigo, ABC-1234, e o novo,
# ABC1D23, em que o segundo algarismo virou letra.
#
# Quando uma parte é igual e o resto muda, ponha as alternativas só no resto:
#
#   pre(?:-1|2x)    acha "pre-1" e "pre2x", não acha "pre1"
#
# Ache as placas dos dois formatos.

import teste

padrao = r"\b[A-Z]{3}(?:-\d{4}|\d[A-Z]\d{2})\b"

teste.acha(padrao, "saiu KLM-4821, entrou QRS7T65", "KLM-4821", "QRS7T65")
teste.nada(padrao, "KLM4821", "QRS-7T65", "AKLM-4821")
