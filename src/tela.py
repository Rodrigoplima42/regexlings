"""Tudo o que é impresso na tela."""

import re
from pathlib import Path

from executor import Situacao
from explicador import explicar
from realce import colorir
from terminal import amarelo, apagado, ciano, negrito, verde, vermelho

MAX_LINHAS_SEM_FIM = 8
LARGURA_BARRA = 30
MARCAS = re.compile(r"[ └─┘↑╵]+")


def cabecalho(curso, exercicio):
    feitos, total = curso.total_feitos, len(curso.exercicios)
    cheio = feitos * LARGURA_BARRA // total
    barra = verde("█" * cheio) + apagado("░" * (LARGURA_BARRA - cheio))
    print(f"{negrito('REGEXLINGS')}  {barra}  {feitos}/{total}\n")
    print(negrito(f"Exercício {exercicio.numero}: {exercicio.titulo}"))
    print(ciano(caminho(exercicio.arquivo)) + "\n")


def resultado(r):
    saida = r.saida
    if r.situacao is Situacao.NAO_TERMINA:
        saida = "\n".join(saida.split("\n")[:MAX_LINHAS_SEM_FIM])
    _saida(saida)

    match r.situacao:
        case Situacao.PASSOU:
            print(verde(negrito("✓ Passou!")))
        case Situacao.NAO_ENTENDEU:
            print(vermelho(negrito("✗ O Python ainda não entendeu o código")))
            _erro(r.erro)
        case Situacao.PADRAO_INVALIDO:
            print(vermelho(negrito("✗ Este padrão não é uma regex válida")))
            _erro_no_padrao(r.erro)
        case Situacao.NOVO_INVALIDO:
            print(vermelho(negrito("✗ O texto novo da troca tem um problema")))
            _erro_no_padrao(r.erro)
        case Situacao.CAIU:
            print(vermelho(negrito("✗ Um erro derrubou o programa")))
            _erro(r.erro)
        case Situacao.FALHOU:
            print(vermelho(negrito("✗ Roda, mas ainda não está certo")))
        case Situacao.NAO_TERMINA:
            print(vermelho(negrito("✗ O programa não termina")))


def _erro(erro):
    print()
    if not erro.linha:
        print(erro.mensagem)
        return
    print(vermelho(f"linha {erro.linha}: ") + erro.mensagem)
    margem = f"{erro.linha:5} | "
    print(apagado(margem) + erro.trecho.replace("\t", " "))
    if erro.coluna > 0:
        print(" " * (len(margem) + erro.coluna - 1) + vermelho("^"))


def _erro_no_padrao(erro):
    print()
    print(erro.mensagem)
    print("    " + erro.trecho)
    if erro.coluna > 0:
        print(" " * (4 + erro.coluna - 1) + vermelho("^"))


def _saida(texto):
    """Só o sinal e as marcas têm cor, para o texto que o exercício testa ficar fácil de ler."""
    if not texto.strip():
        return
    for linha in texto.split("\n"):
        if linha.startswith(("✓", "✗")):
            cor = verde if linha.startswith("✓") else vermelho
            print("  " + cor(linha[0]) + linha[1:])
        elif linha.startswith("padrão: "):
            print("  " + apagado("padrão: ") + ciano(linha.removeprefix("padrão: ")))
        else:
            print("  " + (ciano(linha) if MARCAS.fullmatch(linha) else linha))
    print()


def dicas(exercicio, r, quantas):
    """O botão de dica: explica o erro atual e mostra as primeiras dicas do exercício."""
    print()
    if explicacao := explicar(r):
        print(amarelo(negrito("O que esse erro quer dizer")))
        _recuado(explicacao)
    total = len(exercicio.dicas)
    for numero, dica in enumerate(exercicio.dicas[: max(quantas, 0)], start=1):
        print(amarelo(negrito(f"Dica {numero} de {total}")))
        _recuado(dica)


def teoria(exercicio):
    """O botão de teoria: o que está por trás do exercício, sem entregar a resposta."""
    titulo, _, texto = exercicio.teoria.partition("\n")
    print(amarelo(negrito(f"Teoria: {titulo}")) + "\n")
    for linha in texto.strip("\n").split("\n"):
        # Os exemplos de código são as linhas recuadas.
        print("  " + (colorir(linha) if linha.startswith("    ") else linha) if linha else "")


def _recuado(texto):
    for linha in texto.split("\n"):
        print("  " + linha)
    print()


def solucao(exercicio):
    print(apagado(f"Compare com uma solução possível: {caminho(exercicio.solucao)}"))


def mapa(curso, atual):
    """Uma linha por tópico, para caber na tela."""
    print(negrito(f"Progresso: {curso.total_feitos}/{len(curso.exercicios)}") + "\n")
    for topico, grupo in curso.por_topico:
        marcas = "".join(amarelo("▶") if e == atual else _marca(curso, e) for e in grupo)
        print(f"  {topico:<18} {grupo[0].numero:3} a {grupo[-1].numero:<3}  {marcas}")
    print()


def lista(curso):
    for topico, grupo in curso.por_topico:
        print(negrito(topico))
        for e in grupo:
            print(f"  {_marca(curso, e)} {e.numero:3}  {e.titulo}")
    print(f"\nFeitos: {curso.total_feitos}/{len(curso.exercicios)}")


def _marca(curso, exercicio):
    return verde("✓") if curso.feito(exercicio) else apagado("·")


def fim():
    print(verde(negrito("Você terminou todos os exercícios. Parabéns!")))


def caminho(arquivo):
    """Relativo à pasta atual, se estiver dentro dela."""
    atual = Path.cwd()
    return str(arquivo.relative_to(atual) if arquivo.is_relative_to(atual) else arquivo)
