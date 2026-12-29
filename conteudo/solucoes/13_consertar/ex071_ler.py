# Exercício 71: Leia antes de escrever
#
# Quase sempre, a regex que você encontra foi escrita por outra pessoa. Um
# jeito de conferir se entendeu é inventar um texto que ela aceite.
#
# Desta vez, os padrões estão certos e não mudam. São as respostas que quase
# cabem: conserte cada uma para que ela caiba inteira no padrão dela. Leia por
# partes, da esquerda para a direita. Este é "uma maiúscula, minúsculas e um
# ponto no fim":
#
#   ^[A-Z][a-z]+\.$    acha "Oi.", não acha "oi."

import teste

resposta_1 = "sala 12"
resposta_2 = "ha-ha-ha!"
resposta_3 = "Ana, 27"

teste.acha(r"^sala \d{2}$", resposta_1, resposta_1)
teste.acha(r"^ha(?:-ha){2,}!$", resposta_2, resposta_2)
teste.acha(r"^[A-Z]\w*, (?!0)\d{1,3}$", resposta_3, resposta_3)
