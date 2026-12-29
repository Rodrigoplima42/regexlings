"""Roda os exercícios em outro processo, para que nada neles derrube nem prenda o regexlings."""

import json
import os
import select
import subprocess
import sys
import tempfile
import time
from dataclasses import dataclass
from enum import Enum, auto
from pathlib import Path

LIMITE_SEGUNDOS = 3
LIMITE_SAIDA = 50_000  # bytes

# Memória em KB e tempo de processador em segundos. O segundo só serve para o caso de o regexlings
# ser morto e deixar para trás um exercício que não termina.
COM_LIMITES = 'ulimit -v 1500000; ulimit -t 20; exec "$0" "$@"'


class Situacao(Enum):
    PASSOU = auto()
    NAO_ENTENDEU = auto()  # erro de sintaxe do Python: nem começou a rodar
    PADRAO_INVALIDO = auto()  # o Python entendeu o código, mas não a regex
    NOVO_INVALIDO = auto()  # o texto novo de uma troca pede um grupo ou um código que não existe
    CAIU = auto()  # uma exceção derrubou o programa
    FALHOU = auto()  # uma verificação do teste.py não bateu
    NAO_TERMINA = auto()  # estourou o tempo ou imprimiu sem parar


@dataclass
class Erro:
    """Um problema em um ponto do código ou do padrão. A linha é 0 quando não é de nenhuma específica."""

    mensagem: str
    linha: int = 0
    coluna: int = 0
    trecho: str = ""


@dataclass
class Resultado:
    situacao: Situacao
    saida: str = ""
    erro: Erro | None = None
    falha: dict | None = None  # a primeira verificação que não bateu, como o teste.py a anotou

    @property
    def passou(self):
        return self.situacao is Situacao.PASSOU


def avaliar(exercicio, fonte):
    """A fonte é o arquivo do aluno, o original ou a solução do exercício."""
    with tempfile.TemporaryDirectory(prefix="regexlings-") as pasta:
        anotacao = Path(pasta, "problema.json")
        saida, codigo = _rodar(anotacao, exercicio, fonte, pasta)
        saida = saida.rstrip()
        if codigo is None:
            return Resultado(Situacao.NAO_TERMINA, saida)
        if not anotacao.exists():
            return Resultado(Situacao.PASSOU if codigo == 0 else Situacao.FALHOU, saida)
        problema = json.loads(anotacao.read_text(encoding="utf-8"))

    match problema:
        case {"tipo": "falhas", "falha": falha}:
            return Resultado(Situacao.FALHOU, saida, falha=falha)
        case {"tipo": "padrao" | "novo" as tipo, "mensagem": mensagem, "padrao": padrao, "posicao": posicao}:
            situacao = Situacao.PADRAO_INVALIDO if tipo == "padrao" else Situacao.NOVO_INVALIDO
            return Resultado(situacao, saida, _no_padrao(mensagem, padrao, posicao))
        case {"tipo": tipo, "mensagem": mensagem, "linha": linha, "coluna": coluna}:
            situacao = Situacao.CAIU if tipo == "queda" else Situacao.NAO_ENTENDEU
            return Resultado(situacao, saida, _na_fonte(fonte, mensagem, linha, coluna))


def _rodar(anotacao, exercicio, fonte, pasta):
    """Devolve a saída e o código com que terminou, ou None no lugar dele se precisou ser encerrado."""
    vigia = Path(__file__).with_name("vigia.py")
    # O FutureWarning avisa que [[ e afins podem mudar de sentido em um Python futuro.
    comando = [sys.executable, "-X", "utf8", "-W", "error::SyntaxWarning", "-W", "ignore::FutureWarning"]
    comando += [vigia, anotacao, exercicio.raiz, fonte]
    processo = subprocess.Popen(
        ["sh", "-c", COM_LIMITES, *comando],
        stdin=subprocess.DEVNULL,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        cwd=pasta,
        env={**os.environ, "PYTHON_COLORS": "0"},
    )
    with processo:
        saida = b""
        prazo = time.monotonic() + LIMITE_SEGUNDOS
        try:
            while len(saida) <= LIMITE_SAIDA:
                pronto, _, _ = select.select([processo.stdout], [], [], max(0, prazo - time.monotonic()))
                pedaco = os.read(processo.stdout.fileno(), 65536) if pronto else None
                if pedaco == b"":
                    return saida.decode(errors="replace"), processo.wait(max(0.1, prazo - time.monotonic()))
                if pedaco is None:
                    break
                saida += pedaco
        except subprocess.TimeoutExpired:
            pass
        finally:
            processo.kill()  # não faz nada se já terminou
    return saida.decode(errors="replace"), None


def _na_fonte(fonte, mensagem, linha, coluna):
    linhas = fonte.read_text(encoding="utf-8", errors="replace").splitlines()
    if not 1 <= linha <= len(linhas):
        return Erro(mensagem)
    return Erro(mensagem, linha, coluna, linhas[linha - 1])


def _no_padrao(mensagem, padrao, posicao):
    """A linha é a do padrão, que quase sempre só tem uma. Sem posição, mostra o padrão sem a seta."""
    if posicao is None:
        return Erro(mensagem, 1, 0, padrao)
    antes = padrao[:posicao]
    linha = antes.count("\n")
    return Erro(mensagem, linha + 1, posicao - (antes.rfind("\n") + 1) + 1, padrao.split("\n")[linha])
