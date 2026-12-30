<p align="center">
  <img src="logo.svg" alt="regexlings" width="520">
</p>

100 exercícios curtos para aprender expressões regulares, do primeiro padrão até um
programa que transforma Markdown em HTML. Você conserta o padrão, salva e vê na hora o
que ele achou, marcado embaixo de cada texto:

```
  padrão: <.+>
  ✗ use <i> ou <u>
        └────────┘
      devia achar: "<i>", "<u>"
      achou:       "<i> ou <u>"
```

> [!IMPORTANT]
> - **Tudo aqui foi gerado por IA:** o código, os exercícios, as soluções, as
>   dicas, a teoria, a logo e este texto, com o Claude Code, da Anthropic. Pode
>   haver erros.
> - **Só funciona em Linux.**
> - **Inspirado no [rustlings](https://github.com/rust-lang/rustlings)**, os
>   exercícios de Rust que deram origem à ideia. Este projeto não é oficial nem
>   tem ligação com ele.

Precisa do Python 3.12 ou mais novo, que já vem na maioria das distribuições.
Não há mais nada para instalar: os exercícios 89 a 92 usam o `grep` e o `sed`, que
também já vêm no sistema.

Os padrões são os do Python, mas quase tudo vale também em outras linguagens, nos
editores de código e em comandos como o `grep -E`. A teoria avisa onde o JavaScript e
outras são diferentes. Não é preciso saber programar: quase sempre, só se mexe no
padrão. Um pouco de Python aparece a partir do 36, quando as regex entram em programas.

**Para ler ou imprimir:** a teoria deste curso também está em uma [apostila em PDF](https://github.com/Rodrigoplima42/buglings-curse/blob/main/pdf/apostila-regex.pdf), com desenhos. A numeração é a mesma dos exercícios.

## Como usar

```sh
git clone https://github.com/Rodrigoplima42/regexlings.git
cd regexlings
./regexlings
```

Deixe o programa aberto em um terminal e edite, no seu editor, o arquivo que
ele indicar dentro de `exercicios/`. A cada vez que você salva, ele roda de
novo.

A pasta `exercicios/` é criada na primeira vez que você roda. Ela e o seu
progresso ficam só no seu computador: o git ignora os dois.

| Tecla | O que faz |
|-------|-----------|
| `d` | **Dica.** Explica em português por que o padrão falhou e mostra uma dica. Aperte de novo para a próxima, cada vez mais direta |
| `e` | **Teoria.** Explica o que está por trás do exercício, com outros exemplos e os enganos mais comuns. Aperte de novo para voltar |
| `n` | Vai para o próximo, depois que o exercício passa |
| `p` | Pula o exercício e deixa para depois |
| `l` | Mostra o progresso e permite ir para qualquer exercício |
| `r` | Recomeça o exercício do zero (pede confirmação) |
| `t` | Reseta tudo: devolve todos os exercícios ao original e zera o progresso (pede para digitar `sim`) |
| `s` | Sai. O progresso fica salvo |

Também há comandos avulsos, como `./regexlings rodar 12`, `./regexlings dica 12`
e `./regexlings teoria 12`. Veja todos com `./regexlings ajuda`.

Abra no editor a pasta `regexlings`, e não um arquivo solto: é assim que ele
encontra o `teste.py`.

## Temas

| Exercícios | Tema |
|-----------|------|
| 1 a 4 | O padrão mais simples, o ponto e a barra invertida |
| 5 a 10 | Classes: `[abc]`, `[a-z]`, `\d`, `\w` e acentos |
| 11 a 17 | Repetição: `+`, `?`, `*`, `{2,4}` e a gulosa contra a preguiçosa |
| 18 a 22 | Posições: `^`, `$`, `\b` e o `r` antes das aspas |
| 23 a 29 | Grupos: alternativas, pedaços guardados, nomes e `\1` |
| 30 a 32 | Vizinhança: `(?=...)`, `(?!...)` e `(?<=...)` |
| 33 a 35 | Opções: `(?i)`, `(?m)` e padrões com comentários |
| 36 a 39 | No código: `re.search`, `re.findall`, `re.sub` e o padrão que não termina |
| 40 | Desafio: o registro de um servidor |
| 41 a 50 | No dia a dia: CEP, placa, hora, data, dinheiro, telefone, CPF, e-mail e endereços |
| 51 a 60 | Limpar e trocar: espaços, vírgulas, dados escondidos e trocas com uma função |
| 61 a 70 | A fundo: várias condições juntas, `(?!.*x)`, aspas com `\"` e `(?(1)...)` |
| 71 a 80 | Ler e consertar regex dos outros |
| 81 a 88 | Desempenho: padrões que travam, `a++` e o que deixar para o Python |
| 89 a 94 | Fora do Python: `grep`, `sed` e o que muda no JavaScript |
| 95 a 100 | Projeto: um conversor de Markdown para HTML |

## Como mexer no conteúdo

- `conteudo/originais`: os exercícios como o aluno os recebe. São copiados para
  `exercicios/`, e só o que ainda não existe lá é copiado.
- `conteudo/solucoes`: uma solução para cada exercício.
- `conteudo/dicas`: as dicas, da mais leve à mais direta, separadas por `~`.
- `conteudo/teoria`: a teoria de cada exercício. A primeira linha é o título, e as
  linhas recuadas com 4 espaços são exemplos.
- `teste.py`: as verificações que os exercícios usam, e as marcas embaixo do texto.
- `src/vigia.py`: roda o exercício e anota o que deu errado.
- `src/explicador.py`: a explicação de cada erro e de cada jeito de o padrão falhar.
- `src/realce.py`: as cores dos exemplos da teoria.
- `logo.svg` e `icone.svg`: a logo, com e sem o nome.

A ordem é a do nome dos arquivos.

Depois de mudar algo, rode `./regexlings validar`, ou
`./regexlings validar 12 13` para conferir só alguns: ele confere se todo
original falha, se toda solução passa, se toda falha tem explicação e se nenhuma
teoria está faltando.

## Licença

[MIT](LICENSE). Você pode usar, modificar e distribuir à vontade, mantendo o aviso
da licença. O projeto é entregue como está, sem nenhuma garantia, e o autor não
se responsabiliza por problemas causados pelo uso.
