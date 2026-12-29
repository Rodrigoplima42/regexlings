"""Roda um exercício em um processo separado e anota em um arquivo o que deu errado nele.

Uso: vigia.py <anotação> <raiz do regexlings> <exercício>
"""

import json
import os
import re
import sys
import traceback
import types


def main():
    anotacao, raiz, arquivo = sys.argv[1:]

    def anotar(**problema):
        with open(anotacao, "w", encoding="utf-8") as saida:
            json.dump(problema, saida)
        return 1

    with open(arquivo, "rb") as entrada:
        fonte = entrada.read()
    try:
        codigo = compile(fonte, arquivo, "exec", dont_inherit=True)
    except SyntaxError as erro:
        mensagem = f"{type(erro).__name__}: {erro.msg}"
        return anotar(tipo="sintaxe", mensagem=mensagem, linha=erro.lineno or 0, coluna=erro.offset or 0)

    # Daqui em diante, tudo deve parecer um "python3 exercicio.py" comum.
    modulo = types.ModuleType("__main__")
    modulo.__file__ = arquivo
    sys.modules["__main__"] = modulo
    sys.argv = [arquivo]
    sys.path[0] = os.path.dirname(arquivo)
    sys.path.append(raiz)  # onde está o teste.py
    try:
        exec(codigo, modulo.__dict__)
    except SystemExit:
        raise
    except re.error as erro:
        linha = linha_no(arquivo, erro)
        # Alguns erros não dizem qual é o padrão, mas o teste.py sabe qual era o da vez.
        padrao = erro.pattern or getattr(sys.modules.get("teste"), "padrao_atual", None)
        padrao = padrao if isinstance(padrao, str) else ""
        # A re.sub também lê o texto novo, e um erro nele vem com o mesmo tipo.
        tipo = "novo" if passou_por(erro, "parse_template") else "padrao"
        return anotar(tipo=tipo, mensagem=erro.msg, linha=linha, padrao=padrao, posicao=erro.pos)
    except BaseException as erro:
        mensagem = "".join(traceback.TracebackException.from_exception(erro).format_exception_only())
        return anotar(tipo="queda", mensagem=mensagem.strip(), linha=linha_no(arquivo, erro), coluna=0)

    falhas = getattr(sys.modules.get("teste"), "falhas", [])
    return anotar(tipo="falhas", falha=falhas[0]) if falhas else 0


def passou_por(erro, funcao):
    return any(quadro.name == funcao for quadro in traceback.extract_tb(erro.__traceback__))


def linha_no(arquivo, erro):
    """A linha mais funda que é do exercício, e não de um módulo que ele usa."""
    return max(
        (
            (profundidade, quadro.lineno)
            for profundidade, quadro in enumerate(traceback.extract_tb(erro.__traceback__))
            if quadro.filename == arquivo
        ),
        default=(0, 0),
    )[1]


sys.exit(main())
