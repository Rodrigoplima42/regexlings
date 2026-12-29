# Exercício 64: Só o que está dentro
#
# Com uma condição de cada lado, dá para levar o que está entre dois sinais e
# deixar os sinais:
#
#   (?<=<)\w+(?=>)    em "use <b> aqui", acha "b"
#
# Ache o que está entre colchetes, sem eles.

import teste

padrao = r"(?<=\[)[^\]]*(?=\])"

teste.acha(padrao, "[aviso] luz acabou [setor 7]", "aviso", "setor 7")
teste.nada(padrao, "sem colchetes")
