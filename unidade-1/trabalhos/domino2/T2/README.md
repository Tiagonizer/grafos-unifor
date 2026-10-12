# T2 — Round Trip II

Trabalho 2 da Unidade 1 de **Resolução de Problemas com Grafos** (CCT/UNIFOR).

Grupo B — Problema E.

## Problema

[Round Trip II](https://cses.fi/problemset/task/1678) (CSES). Há `n`
cidades e `m` voos de mão única. Pede-se uma rota que saia de uma cidade,
passe por outras cidades distintas e volte à cidade inicial. Se não
existir nenhuma, a resposta é `IMPOSSIBLE`.

- **Entrada:** `n` e `m`, seguidos de `m` pares `a b` (um voo de `a` para `b`).
- **Saída:** a quantidade `k` de cidades da rota e as `k` cidades na ordem
  de visita, com a primeira repetida no final. Qualquer rota válida é aceita.
- **Limites:** `1 ≤ n ≤ 100.000` e `1 ≤ m ≤ 200.000`.

## Integrantes

- Matheus Correia

## Linguagem

Python 3, sem bibliotecas externas. A submissão aceita foi feita como
Python3 (PyPy3).

## Estrutura

```
T2/
├── README.md
├── acompanhamento/       marcos 1 a 4
├── src/
│   ├── main.py             solução enviada ao juiz (arquivo único)
│   └── main_algs4.py       mesma solução importando as classes do algs4-py
├── evidencias/           comprovante de "Accepted" no juiz
├── apresentacao/         slides (.pptx e .key)
└── dados/
    ├── casos-de-teste.txt   casos comentados
    └── testes/              pares .in/.out + run_tests.sh
```

## Como executar

```sh
cd unidade-1/trabalhos/domino2/T2/src 

# resolve uma entrada (formato do juiz)
python3 main.py < ../dados/testes/sample.in

# mesma solução, importando do algs4-py do repositório
python3 main_algs4.py < ../dados/testes/sample.in

# suíte de testes
bash ../dados/testes/run_tests.sh
```

Saída esperada da suíte:

```
OK   ciclo_de_dois
OK   ciclo_em_outra_componente
OK   dag_com_reencontro
OK   sample
OK   sem_ciclo
```

`main_algs4.py` depende da pasta [`unidade-1/algs4-py`](../../../algs4-py),
que faz parte deste repositório; basta clonar o repositório inteiro.

## Modelagem

Cada cidade é um vértice e cada voo é uma aresta dirigida de `a` para `b`.
O grafo é dirigido, não ponderado, e pode ser desconexo. Uma rota de ida e
volta é um **ciclo dirigido**.

## Propriedade estrutural

O grafo tem ciclo dirigido se, e somente se, a DFS encontra uma **aresta
de retorno**: uma aresta `v → w` em que `w` já foi visitado e ainda está
no caminho atual da busca (`on_stack[w]` verdadeiro).

Se `w` já foi visitado mas saiu da pilha, a aresta não fecha ciclo: é só
um segundo caminho até um vértice já encerrado. Por isso `marked` sozinho
não basta e o critério usa `on_stack`.

## Algoritmo

1. Monta o dígrafo em listas de adjacência.
2. Para cada vértice ainda não marcado, inicia uma DFS. Isso garante que
   ciclos fora do alcance do vértice 1 também sejam encontrados.
3. Ao entrar em um vértice, marca `marked` e `on_stack`; ao sair, desliga
   `on_stack`. Ao descer por uma aresta `v → w`, grava `edge_to[w] = v`.
4. Ao achar um vizinho `w` com `on_stack[w]` verdadeiro, reconstrói o
   ciclo andando de `v` por `edge_to` até `w` e para a busca.
5. Imprime o ciclo, ou `IMPOSSIBLE` se nenhuma DFS achou aresta de retorno.

A execução manual está em [acompanhamento/marco-3.md](acompanhamento/marco-3.md).

## Implementação de referência

O código vem do subconjunto de grafos disponibilizado na disciplina em
[`unidade-1/algs4-py`](../../../algs4-py), recorte Python de *Algorithms,
4th Edition* (Sedgewick & Wayne).

| classe | origem no algs4-py | papel aqui | situação |
|---|---|---|---|
| `Node`, `LinkIterator` | `algs4/utils/linklist.py` | lista ligada da `Bag` | reutilizada |
| `Bag` | `algs4/bag.py` | lista de sucessores de um vértice | reutilizada |
| `Digraph` | `algs4/digraph.py` | o grafo (vetor de `Bag`) | reutilizada |
| `DirectedCycle` | `algs4/directed_cycle.py` | DFS que detecta e reconstrói o ciclo | modificada |

As classes estão copiadas dentro de `src/main.py`, e não importadas,
porque o CSES aceita o envio de um único arquivo. `src/main_algs4.py`
importa `Digraph` e `DirectedCycle` direto do `algs4-py` e sobrescreve
apenas o método `dfs`.

## Alterações e justificativas

- **`DirectedCycle.dfs` recursivo → pilha explícita.** `n` chega a
  100.000; em uma cadeia `1→2→…→n` a recursão teria 100.000 chamadas
  aninhadas, o que estoura o limite de recursão do Python. Cada item da
  pilha guarda o vértice e o iterador dos seus vizinhos: empilhar equivale
  a chamar `dfs(w)` e desempilhar equivale ao retorno da chamada, que é
  quando `on_stack[v]` volta a ser falso. O critério de detecção e a
  reconstrução por `edge_to` são os mesmos do original.
- **Construtor para no primeiro ciclo.** O laço sobre os vértices verifica
  `has_cycle()` antes de iniciar outra DFS, porque o problema pede só um
  ciclo.
- **`Digraph(n + 1)`.** O `algs4` numera os vértices de `0` a `V-1` e o
  enunciado numera as cidades de `1` a `n`. O índice `0` fica sem uso e a
  classe permanece intacta.
- **Arestas inseridas de trás para frente.** `Bag.add` insere na frente da
  lista ligada, então iterar `adj[v]` devolveria as arestas na ordem
  inversa à de leitura. Inserir em ordem inversa cancela esse efeito e
  mantém a ordem de visita do rastreamento do Marco 3.
- **Leitura da entrada.** Feita de uma vez com `sys.stdin.buffer.read()`,
  por causa do volume (até 200.000 linhas).

O detalhamento está em [acompanhamento/marco-4.md](acompanhamento/marco-4.md).

## Complexidade

- **Tempo:** `O(V + E)`. Cada vértice é empilhado uma única vez e cada
  aresta é examinada uma única vez. A reconstrução do ciclo custa `O(V)`.
- **Memória da representação:** `O(V + E)` nas listas de adjacência.
- **Memória auxiliar:** `O(V)` para `marked`, `on_stack`, `edge_to` e a
  pilha explícita.

## Casos especiais

| caso | o que verifica | teste |
|---|---|---|
| Ciclo de comprimento 2 (`a→b` e `b→a`) | menor ciclo possível em um dígrafo | `ciclo_de_dois` |
| Ciclo em componente não alcançável a partir de 1 | a DFS precisa partir de todo vértice não marcado | `ciclo_em_outra_componente` |
| Vértice reencontrado fora da pilha | `marked` sem `on_stack` não é ciclo | `dag_com_reencontro` |
| Grafo sem ciclo | saída `IMPOSSIBLE` | `sem_ciclo` |
| Cadeia longa (`n = 100.000`) | profundidade que motivou a DFS com pilha | — |

Os casos estão comentados em [dados/casos-de-teste.txt](dados/casos-de-teste.txt).

## Evidência do Accepted

Submissão aceita nos 23 testes do CSES, em Python3 (PyPy3):

![Accepted no CSES](evidencias/accepted.png)

## Acompanhamento

| marco | conteúdo |
|---|---|
| [Marco 1](acompanhamento/marco-1.md) | problema, modelagem e classificação do grafo |
| [Marco 2](acompanhamento/marco-2.md) | componentes conexas, excentricidade, raio, diâmetro e centro |
| [Marco 3](acompanhamento/marco-3.md) | estratégia, referências do `algs4` e rastreamento manual |
| [Marco 4](acompanhamento/marco-4.md) | implementação final e adaptações |

## Apresentação

Os slides estão em [apresentacao/](apresentacao/) em dois formatos:
`apresentacao.pptx` (PowerPoint) e `apresentacao.key` (Keynote).
