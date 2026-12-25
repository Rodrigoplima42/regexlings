# Exercício 40: Desafio: o registro do servidor
#
# Um servidor anota o que faz, uma linha por vez: a data, a hora, o tipo entre
# colchetes e a mensagem.
#
# De cada linha do tipo ERRO, guarde a hora e a mensagem inteira. Cuidado com a
# terceira linha: ela fala de um [ERRO], mas é do tipo INFO.
#
# Tudo de que você precisa já apareceu: linhas, símbolos com barra e grupos.

import teste

registro = """\
2026-12-24 08:15:02 [INFO] iniciando
2026-12-24 08:15:09 [ERRO] disco cheio (95%)
2026-12-24 08:16:40 [INFO] corrigido: [ERRO] do disco
2026-12-25 00:00:13 [ERRO] sem rede"""

padrao = r"(?m)^\S+ (\S+) \[ERRO\] (.+)$"

teste.grupos(
    padrao,
    registro,
    ("08:15:09", "disco cheio (95%)"),
    ("00:00:13", "sem rede"),
)
