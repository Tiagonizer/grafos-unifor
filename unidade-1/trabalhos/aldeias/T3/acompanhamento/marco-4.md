### Marco 4 — Adaptação e integração

- **Solução final:** feita em Python, em [src/main.py](../src/main.py). O programa lê `N` e a tabela, monta um `EdgeWeightedGraph` completo (uma aresta para cada par de aldeias, com peso igual à distância), roda o `LazyPrimMST` e imprime as arestas da árvore como `u v`. Na instância do Marco 3 a saída é `1 2`, `2 3` e `2 4`, igual ao rastreamento feito à mão.

- **Classes reutilizadas (sem alteração):**
  - `LazyPrimMST` — o Prim preguiçoso do Marco 3, com `MinPQ` (não usei o `IndexMinPQ`).
  - `Edge` — a aresta com peso.
  - `Bag` — a lista de adjacência de cada vértice.
  - `Node` e `LinkIterator` — a lista encadeada usada pelo `Bag`.

  Foram copiadas do `algs4-py` para dentro do `main.py` porque o juiz aceita um único arquivo. Em cada classe só tirei o código de teste que ficava no final (`if __name__ == "__main__"`).

- **Classes modificadas:**
  - `EdgeWeightedGraph` — tirei o construtor que lê de arquivo (`file=...`). **Motivo:** esse construtor espera uma lista de arestas (`v w peso`), e a entrada deste problema é uma matriz `N x N`. O grafo agora é montado pela função `le_grafo`.
  - `MinPQ.del_min` — troquei `self.pq = self.pq[:-1]` por `self.pq.pop()`. **Motivo:** o `[:-1]` copia a lista inteira a cada remoção, e o grafo completo tem `V(V-1)/2` arestas, então ficava lento demais. O resultado é o mesmo.

- **Código novo (não é do algs4):**
  - **Matriz para arestas:** a matriz é percorrida só no triângulo de cima (`i < j`), porque ela é simétrica e o grafo não é dirigido. Se lesse a matriz toda, cada estrada entraria duas vezes. A diagonal (distância 0) fica de fora.
  - **Numeração:** o `algs4` usa vértices de `0` a `V-1` e o enunciado usa aldeias de `1` a `N`. A aldeia `i` vira o vértice `i-1` na leitura, e na saída somo 1 de volta.
  - **Peso inteiro:** o `Edge` recebe `int` e não `float`, porque as distâncias são inteiras.
  - **Leitura:** feita de uma vez com `sys.stdin.buffer.read()`.

- **Por que Lazy e não o Prim com `IndexMinPQ` do Marco 2:** no Marco 3 o rastreamento foi feito com o `LazyPrimMST`, que usa o `MinPQ` simples, e o enunciado do marco pede o `algs4` sem a fila de prioridade otimizada. Então a implementação final segue o rastreamento. O custo é uma fila com até `E = V(V-1)/2` arestas, em vez de `V` candidatos; o tempo continua `O(E log E) = O(V² log V)`.

- **Dependências diretas:** todas estão no repositório, em [unidade-1/algs4-py](../../../../algs4-py). O `main.py` não importa nada fora da biblioteca padrão do Python (`sys` e `collections.deque`).

- **Execução reproduzível:**

  ```sh
  cd unidade-1/trabalhos/aldeias/T3/src
  python3 main.py < ../dados/testes/instancia_marco3.in
  bash ../dados/testes/run_tests.sh
  ```

  O resultado de uma execução está em [evidencias/execucao.txt](../evidencias/execucao.txt) (Python 3.12, 6 casos, todos `OK`). Os casos estão comentados em [dados/casos-de-teste.txt](../dados/casos-de-teste.txt). Além deles, conferi a saída em 200 mapas aleatórios (árvores de até 30 aldeias): refazendo as distâncias pelas estradas impressas, a tabela da entrada volta igual.

- **Limitação:** com `N = 1000` (cerca de 500 mil arestas) o programa levou uns 6 segundos no Python comum. Não testei no juiz.
