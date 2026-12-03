# T3 — Aldeias

Trabalho 3 da Unidade 1 de **Resolução de Problemas com Grafos** (CCT/UNIFOR).

## Problema

Existe uma região com várias aldeias ligadas por estradas de mão dupla,
com só as estradas necessárias para toda aldeia alcançar as outras. O mapa
se perdeu, mas a tabela com a menor distância entre cada par de aldeias
ainda existe. A tarefa é reconstruir as estradas a partir da tabela.

- **Entrada:** `N` e depois `N` linhas com `N` inteiros (a tabela de distâncias).
- **Saída:** `N - 1` linhas `u v`, uma por estrada, com aldeias de 1 a `N`.
  Qualquer solução com as estradas originais é aceita.

## Integrantes

- Matheus Correia

## Linguagem

Python 3, sem bibliotecas externas (só `sys` e `collections`).

## Estrutura

```
T3/
├── README.md
├── acompanhamento/       marcos 1 a 4
├── src/
│   ├── main.py             solução com LazyPrimMST + MinPQ (classes do algs4 copiadas)
│   └── main_indexpq.py     versão com PrimMST + IndexMinPQ (fila otimizada)
├── evidencias/           registro de uma execução
└── dados/
    ├── casos-de-teste.txt   casos comentados
    └── testes/              pares .in/.out + run_tests.sh
```

## Como executar

```sh
cd unidade-1/trabalhos/aldeias/T3/src

# resolve uma entrada (LazyPrimMST + MinPQ)
python3 main.py < ../dados/testes/sample.in

# resolve uma entrada (PrimMST + IndexMinPQ)
python3 main_indexpq.py < ../dados/testes/sample.in

# suíte de testes (testa só o main.py)
bash ../dados/testes/run_tests.sh
```

O `run_tests.sh` compara a saída linha a linha com o `.out` e só roda o
`main.py`. O `main_indexpq.py` gera as mesmas estradas, mas no `sample` as
imprime em outra ordem (`1 2` / `1 3` / `1 4`, contra `1 3` / `1 2` / `1 4`
no `.out`). Como qualquer ordem é aceita, isso não é erro.

Saída esperada da suíte:

```
OK   cadeia
OK   duas_aldeias
OK   estrela
OK   instancia_marco3
OK   sample
OK   uma_aldeia
```

## Modelagem

Cada aldeia é um vértice. Com a tabela monta-se um grafo completo, não
dirigido, em que o peso da aresta `u-v` é a distância `d[u][v]`. As
estradas são a **árvore geradora mínima** desse grafo: uma aresta que só
repete um caminho mais longo (como `2-3 = 1 + 1` no exemplo 1) pesa mais do
que as estradas que ela substitui, então não entra na árvore.

## Algoritmo

`LazyPrimMST` do algs4, com `MinPQ` (fila de prioridade simples, sem o
`IndexMinPQ`). A fila guarda arestas; as que ficam inúteis (as duas pontas
já na árvore) são descartadas quando saem da fila. O rastreamento manual
está em [acompanhamento/marco-3.md](acompanhamento/marco-3.md).

O `src/main_indexpq.py` é a versão com fila otimizada: `PrimMST` do algs4
com `IndexMinPQ`. A fila guarda no máximo um candidato por vértice (`V`
entradas, não `V(V-1)/2` arestas) e o `decrease_key` atualiza a distância
de um vértice que já está nela. Esta versão lê a matriz direto, sem montar
o `EdgeWeightedGraph`, porque guardar um `Edge` por par estourou a memória
no Kattis. O `edgeTo` guarda um `Edge` só para o melhor candidato de cada
vértice (no máximo `V` vivos).

## Implementação de referência

O código vem de [`unidade-1/algs4-py`](../../../algs4-py).

| classe | origem no algs4-py | situação |
|---|---|---|
| `Node`, `LinkIterator` | `algs4/utils/linklist.py` | reutilizada |
| `Bag` | `algs4/bag.py` | reutilizada |
| `Edge` | `algs4/edge.py` | reutilizada |
| `LazyPrimMST` | `algs4/lazy_prim_mst.py` | reutilizada |
| `EdgeWeightedGraph` | `algs4/edge_weighted_graph.py` | modificada |
| `MinPQ` | `algs4/min_pq.py` | modificada |
| `PrimMST` (só no `main_indexpq.py`) | `algs4/prim_mst.py` | modificada |
| `IndexMinPQ` (só no `main_indexpq.py`) | `algs4/index_min_pq.py` | modificada |

## Alterações e justificativas

Cada alteração tem um comentário `ADAPTADO` no `src/main.py` e no
`src/main_indexpq.py`.

- **`EdgeWeightedGraph`: sem o construtor por arquivo.** Ele lê uma lista
  de arestas, e a entrada aqui é uma matriz.
- **Matriz → arestas.** Só o triângulo de cima (`i < j`) vira aresta, para
  cada estrada entrar uma vez só. A diagonal é ignorada.
- **Aldeias 1..N → vértices 0..N-1.** O algs4 numera de 0; na saída soma-se 1.
- **`MinPQ.del_min`: `pop()` no lugar de `[:-1]`.** O `[:-1]` copia a lista
  a cada remoção, o que é lento com `V(V-1)/2` arestas na fila.
- **Pesos `int`.** As distâncias são inteiras.

Só no `main_indexpq.py`:

- **`PrimMST`: recebe a matriz, não um `EdgeWeightedGraph`.** `g[v][w]` é o
  peso da aresta `v-w`. O `edgeTo` continua guardando `Edge`, mas só um por
  vértice, criado quando a distância melhora.
- **`IndexMinPQ.swap`: atualiza o `qp` a cada troca.** No original só o
  `insert` atualizava, e o `decrease_key` olhava a posição errada.
- **`IndexMinPQ.contains`: `qp[i] != -1`.** O original buscava na lista
  `keys`, em `O(n)`.
- **`IndexMinPQ.del_min`: `swap` e `pop()` no lugar de `[:-1]`.**
- **Matriz como lista de listas de `int`.** A entrada já é a matriz de
  distâncias, então ela é usada direto em vez de virar `EdgeWeightedGraph`.

O detalhamento está em [acompanhamento/marco-4.md](acompanhamento/marco-4.md).

## Complexidade

- **Tempo:** `O(V² log V)`. O grafo completo tem `E = V(V-1)/2` arestas e
  cada uma entra e sai da fila uma vez, a `O(log E)`.
- **Memória:** `O(V²)`, pela matriz e pelas listas de adjacência.

No `main_indexpq.py`, a fila tem no máximo `V` entradas e o `visit` varre
a linha da matriz de cada vértice (`O(V²)` leituras no total). O
`decrease_key` custa `O(log V)`, então o pior caso continua `O(V² log V)`.
A memória fica em `O(V²)` só pela matriz, sem as listas de adjacência.

## Casos especiais

| caso | o que verifica | teste |
|---|---|---|
| `N = 1` | saída vazia | `uma_aldeia` |
| `N = 2` | única estrada possível | `duas_aldeias` |
| Aresta que soma estradas (`2-3 = 1 + 1`) | não pode entrar na árvore | `sample` |
| Árvore em cadeia | muitas arestas redundantes | `cadeia` |

Os casos estão comentados em [dados/casos-de-teste.txt](dados/casos-de-teste.txt).

## Acompanhamento

| marco | conteúdo |
|---|---|
| [Marco 1](acompanhamento/marco-1.md) | formulação |
| [Marco 2](acompanhamento/marco-2.md) | escolha do algoritmo |
| [Marco 3](acompanhamento/marco-3.md) | rastreamento manual |
| [Marco 4](acompanhamento/marco-4.md) | adaptação e integração |
