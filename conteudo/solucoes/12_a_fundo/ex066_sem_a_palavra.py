# Exercício 66: Linhas sem uma palavra
#
# Para recusar um símbolo há [^x]. Para recusar uma palavra em qualquer lugar
# da linha, confere-se do começo dela que a palavra não vem:
#
#   ^(?!.*sal).+$    acha "pão doce", não acha "pão com sal"
#
# Ache as linhas do registro que não falam de "teste".

import teste

registro = "entrou ana\nteste de rede\nsaiu ana\nfim do teste"

padrao = r"(?m)^(?!.*teste).+$"

teste.acha(padrao, registro, "entrou ana", "saiu ana")
