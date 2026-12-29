# Exercício 92: Barras demais
#
# No sed, a barra separa as partes do comando. Se ela também faz parte do
# padrão, o sed se confunde. Uma saída é escrever \/ . Outra, mais legível, é
# usar um separador diferente, que pode ser quase qualquer símbolo:
#
#   echo 'a/b' | sed 's#/#-#'    mostra a-b
#
# Passe as datas de 24/12/2026 para 2026-12-24.

import teste

datas = """\
natal: 24/12/2026
reis: 06/01/2027
"""

comando = r"sed -E 's/([0-9]+)/([0-9]+)/([0-9]+)/\3-\2-\1/' datas.txt"

teste.terminal(comando, {"datas.txt": datas}, "natal: 2026-12-24", "reis: 2027-01-06")
