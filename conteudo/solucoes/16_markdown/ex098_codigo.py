# Exercício 98: Projeto: o código não se mexe
#
# O que está entre crases é código, e nele os asteriscos são só asteriscos. Se
# o forte for trocado em separado, ele estraga o código.
#
# A saída é achar os dois com um padrão só, lido da esquerda para a direita: se
# uma crase vier antes, o código inteiro é levado, com asteriscos e tudo. A
# função vê qual dos dois grupos achou algo.
#
# Acrescente ao padrão a alternativa do código, com o nome que a função usa.

import teste


def trocar(achado):
    if achado["codigo"] is not None:
        return f"<code>{achado['codigo']}</code>"
    return f"<strong>{achado['forte']}</strong>"


padrao = r"`(?P<codigo>[^`]+)`|\*\*(?P<forte>.+?)\*\*"

teste.troca(padrao, trocar, "use **já** o `sed`", "use <strong>já</strong> o <code>sed</code>")
teste.troca(padrao, trocar, "`2 ** 3 ** 2`", "<code>2 ** 3 ** 2</code>")
