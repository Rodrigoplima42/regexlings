# Exercício 73: Onde termina o ou
#
# Este padrão devia aceitar só arquivos .jpg e .png. Ele passou nos testes de
# quem o escreveu, que só experimentou nomes certos.
#
# Leia como a regex lê: a barra em pé divide o padrão inteiro em dois. O que
# está de cada lado?

import teste

padrao = r"\.(?:jpg|png)$"

teste.acha(padrao, "praia.jpg", ".jpg")
teste.acha(padrao, "logo.png", ".png")
teste.nada(padrao, "praia.jpg.exe", "arquivopng")
