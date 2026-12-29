"""As verificações usadas pelos exercícios. Cada uma mostra o texto e marca embaixo o que o padrão achou."""

import ast
import os
import re
import shlex
import subprocess
import sys
import tempfile
from itertools import accumulate
from pathlib import Path

MAX_PEDACOS = 8
LINHA_COMPRIDA = 200  # uma linha maior que isso aparece cortada
COMECO_DA_LINHA = 60
PROGRAMAS = ("grep", "sed")

# Para o regexlings explicar o que houve: de cada verificação que não bateu, o que saiu e o que devia.
falhas = []
padrao_atual = None


def acha(padrao, texto, *esperados):
    """Confere se o padrão acha exatamente estes pedaços do texto, nesta ordem."""
    if not all(isinstance(esperado, str) for esperado in esperados):
        raise TypeError("o teste.acha recebe os pedaços esperados como textos soltos, separados por vírgula")
    achados = _procurar(padrao, texto)
    obtidos = [achado[0] for achado in achados]
    certo = obtidos == list(esperados)
    _mostrar(certo, texto, achados)
    if not certo:
        print("    devia achar:", _lista(esperados))
        print("    achou:      ", _lista(obtidos), flush=True)
        falhas.append({"tipo": "acha", "padrao": _texto_do(padrao), "obtido": obtidos, "esperado": esperados})


def nada(padrao, *textos):
    """Confere se o padrão não acha nada em nenhum destes textos."""
    for texto in textos:
        acha(padrao, texto)


def grupos(padrao, texto, *esperados):
    """Confere o que cada par de parênteses guardou, em cada vez que o padrão foi achado."""
    if not all(isinstance(esperado, tuple) for esperado in esperados):
        raise TypeError('o teste.grupos recebe uma tupla para cada trecho, como ("a", "b") ou ("a",)')
    achados = _procurar(padrao, texto)
    obtidos = [achado.groups() for achado in achados]
    _conferir_grupos(padrao, texto, achados, obtidos, list(esperados), "grupos", _tupla)


def nomes(padrao, texto, **esperado):
    """Confere o que cada grupo com nome guardou, na primeira vez que o padrão foi achado."""
    achados = _procurar(padrao, texto)[:1]
    obtidos = [achado.groupdict() for achado in achados]
    _conferir_grupos(padrao, texto, achados, obtidos, [esperado], "nomes", _dicionario)


def troca(padrao, novo, texto, esperado):
    """Confere como o texto fica quando tudo o que o padrão acha é trocado pelo novo, como na re.sub."""
    achados = _procurar(padrao, texto)
    obtido = re.sub(padrao, novo, texto)
    certo = obtido == esperado
    _mostrar(certo, texto, achados)
    if certo:
        print("    virou:", _aspas(obtido), flush=True)
        return
    print("    devia virar:", _aspas(esperado))
    print("    virou:      ", _aspas(obtido), flush=True)
    novo = novo if isinstance(novo, str) else ""
    falhas.append({"tipo": "troca", "padrao": _texto_do(padrao), "novo": novo, "achou": bool(achados)})


def terminal(comando, arquivos, *esperadas):
    """Roda um grep ou um sed de verdade, em uma pasta temporária com estes arquivos, e confere as linhas que saem."""
    partes = shlex.split(comando)
    if not partes or partes[0] not in PROGRAMAS:
        raise ValueError("o teste.terminal só roda o grep e o sed")
    with tempfile.TemporaryDirectory(prefix="regexlings-") as pasta:
        for nome, texto in arquivos.items():
            Path(pasta, nome).write_text(texto, encoding="utf-8")
        # Em inglês, para o regexlings reconhecer as reclamações.
        fim = subprocess.run(
            partes,
            cwd=pasta,
            stdin=subprocess.DEVNULL,
            capture_output=True,
            encoding="utf-8",
            errors="replace",
            timeout=2,
            env={**os.environ, "LC_ALL": "C.UTF-8", "LANGUAGE": ""},
        )
    linhas, reclamacao = fim.stdout.splitlines(), fim.stderr.strip()
    certo = linhas == list(esperadas)
    print("✓" if certo else "✗", "$", comando)
    if reclamacao:
        print("    reclamou:", reclamacao)
    if certo:
        print("    mostrou:", _lista(linhas), flush=True)
        return
    print("    devia mostrar:", _lista(esperadas))
    print("    mostrou:      ", _lista(linhas), flush=True)
    falhas.append({"tipo": "terminal", "reclamacao": reclamacao, "obtido": linhas, "esperado": esperadas})


def igual(obtido, esperado):
    """Confere se o valor obtido é o esperado."""
    certo = obtido == esperado
    print("✓" if certo else "✗", _primeiro_argumento(sys._getframe(1)))
    if not certo:
        print("    esperado:", repr(esperado))
        print("    obtido:  ", repr(obtido), flush=True)
        falhas.append({"tipo": "igual"})


def _procurar(padrao, texto):
    global padrao_atual
    if padrao != padrao_atual:
        padrao_atual = padrao
        escrito = _texto_do(padrao)
        if "\n" not in escrito:
            # Entre aspas se, sem elas, um espaço em uma das pontas passaria despercebido.
            print("padrão:", _visivel(escrito) if escrito.strip() == escrito != "" else _aspas(escrito), flush=True)
    return list(re.finditer(padrao, texto))


def _conferir_grupos(padrao, texto, achados, obtidos, esperados, tipo, escrever):
    certo = obtidos == esperados
    _mostrar(certo, texto, achados)
    if certo:
        print("    guardou:", _lista(obtidos, escrever), flush=True)
        return
    print("    devia guardar:", _lista(esperados, escrever))
    print("    guardou:      ", _lista(obtidos, escrever), flush=True)
    falhas.append({"tipo": tipo, "padrao": _texto_do(padrao), "obtido": obtidos, "esperado": esperados})


def _mostrar(certo, texto, achados):
    trechos = [achado.span() for achado in achados]
    if texto.endswith("\n") or any("\n" in (achado[0][:1], achado[0][-1:]) for achado in achados):
        # Uma marca embaixo de um fim de linha não diz nada: mostra tudo em uma linha só, com o \n escrito.
        lugares = [0, *accumulate(len(_visivel(simbolo)) for simbolo in texto)]
        trechos = [(lugares[inicio], lugares[fim]) for inicio, fim in trechos]
        texto = _visivel(texto)

    marcas = [" "] * (len(texto) + 1)
    for inicio, fim in trechos:
        if fim - inicio > 1:
            marcas[inicio:fim] = "└" + "─" * (fim - inicio - 2) + "┘"
        elif marcas[inicio] == " ":
            marcas[inicio] = "↑" if fim > inicio else "╵"  # o segundo é um achado vazio

    sinal, inicio = "✓" if certo else "✗", 0
    for linha in texto.split("\n"):
        fim = inicio + len(linha)
        print(sinal, _cortar(linha))
        # Um pedaço pode passar de uma linha para a outra.
        ate = fim + 1 if len(linha) <= LINHA_COMPRIDA else inicio + COMECO_DA_LINHA
        embaixo = "".join(marcas[inicio:ate]).rstrip()
        if embaixo:
            print(" ", embaixo)
        sinal, inicio = " ", fim + 1
    sys.stdout.flush()


def _texto_do(padrao):
    return padrao.pattern if isinstance(padrao, re.Pattern) else padrao


def _visivel(texto):
    """Troca o que não aparece na tela, como o fim de linha, pelo código que se escreve em Python."""
    return "".join(c if c.isprintable() else repr(c)[1:-1] for c in texto)


def _cortar(linha):
    if len(linha) <= LINHA_COMPRIDA:
        return linha
    return f"{linha[:COMECO_DA_LINHA]}… (e mais {len(linha) - COMECO_DA_LINHA} símbolos)"


def _aspas(texto):
    if texto is None:
        return "nada"
    aspa = "'" if '"' in texto else '"'
    return aspa + _cortar(_visivel(texto)) + aspa


def _tupla(valores):
    return "(" + ", ".join(map(_aspas, valores)) + ")"


def _dicionario(valores):
    return "  ".join(f"{nome}={_aspas(valor)}" for nome, valor in valores.items()) or "nenhum nome"


def _lista(itens, escrever=_aspas):
    if not itens:
        return "nada"
    escritos = [escrever(item) for item in itens[:MAX_PEDACOS]]
    if len(itens) > MAX_PEDACOS:
        escritos.append(f"e mais {len(itens) - MAX_PEDACOS}")
    return ", ".join(escritos)


def _primeiro_argumento(quadro):
    """O argumento como está escrito no exercício: igual(dobro(4), 8) se descreve como "dobro(4)"."""
    linha, ultima, inicio, fim = list(quadro.f_code.co_positions())[quadro.f_lasti // 2]
    try:
        with open(quadro.f_code.co_filename, "rb") as arquivo:
            linhas = arquivo.read().splitlines()[linha - 1 : ultima]
        # As colunas são contadas em bytes. O corte do fim vem antes, para valer em uma linha só.
        linhas[-1] = linhas[-1][:fim]
        linhas[0] = linhas[0][inicio:]
        chamada = b"\n".join(linhas).decode()
        return ast.get_source_segment(chamada, ast.parse(chamada).body[0].value.args[0])
    except (OSError, SyntaxError, IndexError, AttributeError):
        return f"linha {linha}"
