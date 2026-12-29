"""Explica em português, sem jargão, o que cada erro quer dizer e por que uma verificação não bateu."""

import re

from executor import Situacao

APAGAR = "\b"  # o que "\b" vira quando falta o r antes das aspas
GRUPOS_SEM_O_R = re.compile(r"[\x01-\x07]")  # e o que viram "\1", "\2"...


def explicar(resultado):
    """A explicação do que deu errado, ou None se não houver uma."""
    match resultado.situacao:
        case Situacao.NAO_TERMINA:
            return NAO_TERMINA.strip()
        case Situacao.PADRAO_INVALIDO:
            return _procurar(PADROES, resultado.erro.mensagem)
        case Situacao.NOVO_INVALIDO:
            return _procurar(NOVOS, resultado.erro.mensagem)
        case Situacao.NAO_ENTENDEU | Situacao.CAIU:
            return _procurar(PYTHON, resultado.erro.mensagem)
        case Situacao.FALHOU if resultado.falha:
            return _comparar(resultado.falha)
    return None


def _procurar(tabela, mensagem):
    """A primeira que servir é a usada, então as mais específicas vêm antes."""
    return next((texto.strip() for padrao, texto in tabela if re.search(padrao, mensagem)), None)


def _comparar(falha):
    """Diz de que jeito o que o padrão achou é diferente do que devia."""
    if falha["tipo"] == "igual":
        return None
    if falha["tipo"] == "terminal":
        return _comparar_linhas(falha).strip()
    if APAGAR in falha["padrao"]:
        return SEM_O_R.strip()
    if GRUPOS_SEM_O_R.search(falha["padrao"] + falha.get("novo", "")):
        return GRUPO_SEM_O_R.strip()
    if falha["tipo"] == "troca":
        return _comparar_troca(falha).strip()
    obtidos, esperados = falha["obtido"], falha["esperado"]
    if not obtidos:
        return NAO_ACHOU_NADA.strip()
    if falha["tipo"] == "nomes":
        return NOMES.strip()
    if falha["tipo"] == "grupos":
        return _comparar_grupos(obtidos, esperados).strip()
    return _comparar_achados(obtidos, esperados).strip()


def _comparar_troca(falha):
    if not falha["achou"]:
        return NAO_ACHOU_NADA
    return CIFRAO if re.search(r"\$[\d<{&]", falha["novo"]) else TROCA


def _comparar_linhas(falha):
    """O que um grep ou um sed mostrou, comparado com o que devia."""
    if falha["reclamacao"]:
        return _procurar(TERMINAL, falha["reclamacao"])
    obtidas, esperadas = falha["obtido"], falha["esperado"]
    if not obtidas:
        return NENHUMA_LINHA
    if any(linha not in esperadas for linha in obtidas) and any(linha not in obtidas for linha in esperadas):
        return LINHAS_DIFERENTES
    return LINHAS_DEMAIS if len(obtidas) > len(esperadas) else LINHAS_DE_MENOS


def _comparar_grupos(obtidos, esperados):
    """Cada item é a lista do que os parênteses guardaram em um dos trechos achados."""
    if esperados and len(obtidos[0]) != len(esperados[0]):
        return FALTAM_GRUPOS if len(obtidos[0]) < len(esperados[0]) else SOBRAM_GRUPOS
    return GRUPOS if len(obtidos) == len(esperados) else QUANTIDADE_DE_TRECHOS


def _comparar_achados(obtidos, esperados):
    if "" in obtidos:
        return VAZIO
    sobrando = [o for o in obtidos if o not in esperados]
    faltando = [e for e in esperados if e not in obtidos]
    if any(e in o for o in sobrando for e in faltando):
        return PEGOU_DEMAIS
    if any(o in e for o in obtidos for e in faltando):
        return PEGOU_DE_MENOS
    if sobrando and faltando:
        return OUTRA_COISA
    if sobrando or len(obtidos) > len(esperados):
        return ACEITA_DEMAIS
    return ACEITA_DE_MENOS


NAO_TERMINA = """
A busca não terminou, e precisei encerrá-la. Costuma ser uma repetição
dentro de outra, como em (a+)+, ou partes seguidas que aceitam os mesmos
símbolos, como em .*.* : quando o texto não serve, o Python tenta todas as
maneiras de dividi-lo entre elas. Em um texto enorme, até uma repetição só
pesa, se a busca a recomeça em cada símbolo.
"""

# Quando a verificação não bate

SEM_O_R = """
Sem o r antes das aspas, o Python troca \\b por um caractere invisível, o de
apagar, antes de a regex ver o padrão. Por isso ele aparece como \\x08 aí em
cima.
"""

GRUPO_SEM_O_R = """
Sem o r antes das aspas, o Python troca \\1 por um caractere invisível, o de
número 1, antes de a regex ver. Por isso ele aparece como \\x01 aí em cima.
"""

NAO_ACHOU_NADA = """
O padrão não achou nada nesse texto. Todas as partes dele precisam aparecer,
na mesma ordem e sem nada no meio. Um jeito de descobrir qual atrapalha é
tirar pedaços do fim do padrão até ele achar alguma coisa.
"""

VAZIO = """
O padrão achou o vazio, marcado com ╵. Isso acontece quando tudo nele é
opcional: o * e o ? aceitam zero vezes, e zero vezes cabe em qualquer lugar.
"""

PEGOU_DEMAIS = """
O padrão achou o lugar certo, mas levou coisa a mais. Veja nas marcas onde
ele começa e onde para: uma repetição pode estar pegando tudo o que
consegue, ou há no padrão algo que não devia estar no resultado.
"""

PEGOU_DE_MENOS = """
O padrão achou só uma parte do que devia. Veja nas marcas onde ele para: o
que vem logo depois ainda não está descrito no padrão, ou precisa de uma
repetição.
"""

OUTRA_COISA = """
O padrão achou o que não devia e deixou passar o que devia. Compare as duas
listas aí em cima: o que o padrão descreve é outra coisa.
"""

ACEITA_DEMAIS = """
O padrão aceita coisas que não devia. Veja nas marcas o que ele achou a mais
e procure a parte do padrão que deixou aquilo passar.
"""

ACEITA_DE_MENOS = """
O padrão achou uma parte do que devia e deixou o resto passar. Compare um
texto que ele achou com um que não achou: a diferença entre os dois é o que
falta aceitar.
"""

FALTAM_GRUPOS = """
Cada par de parênteses guarda um pedaço, e no padrão há menos pares do que
devia. Ponha um em volta de cada parte que o teste quer guardar.
"""

SOBRAM_GRUPOS = """
Cada par de parênteses guarda um pedaço, e no padrão há mais pares do que
devia. Os que só servem para agrupar podem ser escritos como (?:...), que
não guarda nada.
"""

GRUPOS = """
O padrão achou o trecho, mas os parênteses guardaram outra coisa. Veja quais
partes do padrão estão dentro deles.
"""

QUANTIDADE_DE_TRECHOS = """
Os parênteses estão no lugar, mas o padrão não achou os trechos que devia.
Veja nas marcas onde ele achou e onde não.
"""

NOMES = """
O padrão achou o trecho, mas os nomes ou o que eles guardam não são os
pedidos. Um pedaço com nome se escreve (?P<nome>...), e o nome precisa ser
igual ao do teste.
"""

CIFRAO = """
O $1 é de outras linguagens. No Python, o que o primeiro par de parênteses
guardou se escreve \\1 no texto novo, e o $ é só um cifrão.
"""

TROCA = """
O padrão achou algo, mas o texto não ficou como devia. As marcas mostram o
que foi trocado. Se elas estão no lugar certo, o problema é o texto novo; se
não, é o padrão.
"""

NENHUMA_LINHA = """
O comando não mostrou nada: nenhuma linha serviu. O grep e o sed não
reclamam quando o padrão está escrito de um jeito que eles não conhecem.
"""

LINHAS_DIFERENTES = """
O comando rodou, mas as linhas que saíram não são as pedidas. Compare uma de
cada lista: o que muda entre elas mostra o que falta.
"""

LINHAS_DEMAIS = """
O comando mostrou linhas a mais. Veja o que elas têm em comum e o que, no
padrão, deixou passar.
"""

LINHAS_DE_MENOS = """
O comando deixou de mostrar uma parte das linhas. Compare uma que saiu com
uma que ficou de fora.
"""

# Reclamações do grep e do sed. As aspas em volta do s mudam de uma versão para outra.
TERMINAL = [
    (
        r"stray \\ before",
        """
O grep não conhece esse código com barra e o leu como a letra sozinha. Na
forma dele, um algarismo é [0-9].
""",
    ),
    (
        r"unterminated .s. command",
        """
O comando s do sed tem três separadores, como em s/isto/aquilo/, e falta o
último.
""",
    ),
    (
        r"unknown option to .s.",
        """
O sed achou que o comando s já tinha acabado e não entendeu o que veio
depois. Isso acontece quando o separador, que costuma ser a / , aparece
também dentro do padrão ou do texto novo.
""",
    ),
    (
        r"invalid reference",
        """
O texto novo pede um grupo que o padrão não tem. No sed sem a opção -E, os
parênteses comuns são só parênteses, e não guardam nada.
""",
    ),
    (
        r"Unmatched",
        """
Um parêntese, colchete ou chave foi aberto e nunca foi fechado, ou o
contrário. Para ser só um símbolo, ele precisa de uma barra antes.
""",
    ),
    (
        r"No such file or directory",
        """
O comando procurou um arquivo que não existe. Confira o nome dele e se o
padrão está todo entre aspas: um espaço fora delas começa outra parte do
comando.
""",
    ),
    (
        r"(unrecognized|invalid|unknown) option",
        """
O comando não conhece essa opção. As que aparecem aqui são -E, -o, -i e -v,
e elas vêm antes do padrão.
""",
    ),
    (
        r"",
        """
O programa não entendeu o comando. O que ele disse está logo acima.
""",
    ),
]

# Mensagens do módulo re sobre o texto novo de uma troca
NOVOS = [
    (
        r"invalid group reference",
        """
No texto novo, uma barra com um número é o que um par de parênteses do padrão
guardou, e o padrão não tem tantos.
""",
    ),
    (
        r"bad escape",
        """
O texto novo não é um padrão: códigos como \\d e \\s não valem nele. Escreva
o que deve aparecer, ou o número de um grupo, como em \\1.
""",
    ),
    (
        r"",
        """
O texto novo pede um grupo de um jeito que o Python não entende. As duas
formas são \\1, pelo número, e \\g<nome>, pelo nome.
""",
    ),
]

# Mensagens do módulo re
PADROES = [
    (
        r"unterminated subpattern",
        """
Um parêntese foi aberto e nunca foi fechado. A seta mostra qual. Se era para
ser um parêntese de verdade, escreva \\( com a barra.
""",
    ),
    (
        r"unbalanced parenthesis",
        """
Há um parêntese fechando algo que não foi aberto. Se era para ser um
parêntese de verdade, escreva \\) com a barra.
""",
    ),
    (
        r"unterminated character set",
        """
Um colchete foi aberto e nunca foi fechado. Um ] logo depois do [ conta como
um ] de verdade, e não como o fim.
""",
    ),
    (
        r"nothing to repeat",
        """
Um *, + ou ? repete o que vem antes dele, e aqui não há nada antes. Para
achar o próprio símbolo, ponha uma barra: \\*, \\+ ou \\?
""",
    ),
    (
        r"multiple repeat",
        """
Há duas repetições seguidas, e a segunda não tem o que repetir. Para repetir
um pedaço que já tem repetição, ponha-o entre parênteses: (a+){3}
""",
    ),
    (
        r"bad character range",
        """
Dentro dos colchetes, um traço entre dois símbolos forma uma faixa, e a que
está aí não existe: o primeiro precisa vir antes do segundo. Para ser só um
traço, ponha-o no começo ou no fim: [a-z-]
""",
    ),
    (
        r"min repeat greater",
        """
Entre as chaves, o menor número vem primeiro: {2,4} é de 2 a 4 vezes.
""",
    ),
    (
        r"bad escape \(end of pattern\)",
        """
O padrão termina com uma barra invertida, que precisa de algo depois dela.
Para achar uma barra de verdade, use duas: \\\\
""",
    ),
    (
        r"(bad|incomplete) escape",
        """
Uma barra com uma letra é um código, como \\d, e este não existe no Python
ou está pela metade. Para achar só a letra, tire a barra.
""",
    ),
    (
        r"invalid group reference",
        """
O número depois da barra é o de um par de parênteses, contado da esquerda
para a direita a partir do 1, e não há tantos no padrão antes desse ponto.
""",
    ),
    (
        r"unknown extension \?<\w",
        """
No Python, o nome de um grupo leva um P: (?P<nome>...). Sem o P é como
outras linguagens escrevem.
""",
    ),
    (
        r"unknown extension|unexpected end of pattern|missing :|unknown flag|missing -, :|missing flag",
        """
Um ( seguido de ? começa um grupo especial, e este não existe. Os que mais
se usam são (?:...), (?P<nome>...), (?=...), (?!...), (?<=...), (?<!...) e
(?i).
""",
    ),
    (
        r"unknown group name",
        """
O padrão se refere a um nome que nenhum grupo antes desse ponto tem.
""",
    ),
    (
        r"redefinition of group name",
        """
Dois grupos têm o mesmo nome, e cada um precisa de um só seu.
""",
    ),
    (
        r"group name|missing <|missing >",
        """
O nome de um grupo é como o de uma variável: só letras, algarismos e _, sem
espaço e sem começar com um algarismo. Ele fica entre < e >.
""",
    ),
    (
        r"look-behind requires fixed-width",
        """
O que está em (?<=...) ou (?<!...) precisa ter sempre o mesmo tamanho, então
não pode haver ali *, +, ? nem alternativas de tamanhos diferentes.
""",
    ),
    (
        r"global flags not at the start",
        """
Uma opção como (?i) vale para o padrão inteiro, então precisa ser a primeira
coisa nele.
""",
    ),
    (
        r"",
        """
O Python não entendeu essa parte do padrão. Se há ali um símbolo especial
que devia ser só um símbolo, ponha uma barra invertida antes dele.
""",
    ),
]

# Mensagens do próprio Python
PYTHON = [
    (
        r"was never closed",
        """
No código, um parêntese, colchete ou chave foi aberto e nunca foi fechado. A
seta mostra qual.
""",
    ),
    (
        r"unterminated (f-|t-)?string literal|unterminated triple-quoted",
        """
Um texto foi aberto com aspas e nunca foi fechado. O fim precisa das mesmas
aspas do começo. Se o padrão tem aspas duplas dentro, escreva-o entre aspas
simples: r'"a"'
""",
    ),
    (
        r"invalid escape sequence",
        """
Falta o r antes das aspas. Sem ele, o Python tenta entender a barra
invertida antes da regex, e essa combinação não existe em um texto comum.
Escreva r"..."
""",
    ),
    (
        r"cannot assign to",
        """
O lado esquerdo do = precisa ser um nome em que dê para guardar o valor.
""",
    ),
    (
        r"expected an indented block|unexpected indent|unindent does not match|inconsistent use of tabs",
        """
Os espaços no começo desta linha não combinam com os das linhas em volta. O
que está dentro de um def ou de um if fica recuado com 4 espaços, e o resto
não tem espaço nenhum.
""",
    ),
    (
        r"^(SyntaxError|IndentationError|TabError)",
        """
O problema está no código em Python, e não na regex. Olhe a seta e um pouco
antes dela: costuma faltar ou sobrar uma aspa, uma vírgula ou um parêntese.
""",
    ),
    (
        r"'NoneType' object",
        """
Quando o padrão não acha nada, re.search devolve None, que não tem pedaços
para pegar. Confira se achou antes de usar o resultado.
""",
    ),
    (
        r"no such group|unknown group name",
        """
O código pede um grupo que o padrão não tem. O 0 é o trecho inteiro, o 1 é o
do primeiro par de parênteses, e assim por diante.
""",
    ),
    (
        r"NameError",
        """
O Python não conhece esse nome. Ou ele está escrito de outro jeito, ou falta
o import no começo do arquivo, ou faltam as aspas em volta de um texto.
""",
    ),
    (
        r"ModuleNotFoundError|ImportError",
        """
O programa usa um módulo que não existe com esse nome.
""",
    ),
    (
        r"AttributeError",
        """
Não existe nada com esse nome depois do ponto. Confira se está escrito
certo.
""",
    ),
    (
        r"teste\.(acha|grupos) recebe",
        """
O padrão nem chegou a ser testado: o problema está no jeito de chamar o
teste, mais abaixo no arquivo. Se você mudou essa linha sem querer, desfaça.
""",
    ),
    (
        r"expected str instance",
        """
A função da troca precisa devolver um texto, e devolveu outra coisa. Um
número vira texto com str(...).
""",
    ),
    (
        r"can't multiply sequence|unsupported operand|can only concatenate",
        """
O que a regex acha é sempre texto, mesmo que só tenha algarismos. Para fazer
contas, passe para número com int(...).
""",
    ),
    (
        r"^KeyError",
        """
O código procurou em um dicionário algo que não está nele. Se é uma função de
troca, o padrão achou um texto que o dicionário não tem.
""",
    ),
    (
        r"TimeoutExpired",
        """
O comando não terminou, e precisei encerrá-lo.
""",
    ),
    (
        r"No closing quotation",
        """
No comando, uma aspa foi aberta e nunca foi fechada.
""",
    ),
    (
        r"o teste\.terminal só roda",
        """
Aqui, o comando precisa começar com grep ou com sed, e nenhum outro programa é
chamado.
""",
    ),
    (
        r"first argument must be string",
        """
O padrão precisa ser um texto, entre aspas, ou o resultado de re.compile.
""",
    ),
    (
        r"argument|parameter",
        """
A função foi chamada com valores a mais, a menos ou com um nome que ela não
conhece.
""",
    ),
    (
        r"",
        """
O programa parou nesta linha. O problema está no código em Python, e não na
regex.
""",
    ),
]
