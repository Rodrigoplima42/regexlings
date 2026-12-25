# Exercício 9: E o ç?
#
# A faixa a-z só tem as 26 letras sem acento. O ç e as letras acentuadas do
# português ficam em outra faixa, de à até ú:
#
#   [à-ú]    acha "ç", "ã" e "é", não acha "a"
#
# O \w também aceita letras com acento, mas junto vêm os algarismos e o _ .
#
# Ache as palavras de três letras.

import teste

padrao = r"[a-zà-ú][a-zà-ú][a-zà-ú]"

teste.acha(padrao, "pão, mel, chá", "pão", "mel", "chá")
teste.nada(padrao, "123", "a_b")
