### Marco 2 — Escolha do algoritmo

- **Algoritmo escolhido (Kruskal ou Prim):** Prim, com `IndexMinPQ`. O problema pede o mapa com o mínimo de estradas que conecta todas as aldeias e é consistente com a tabela de distâncias. Isso é uma árvore geradora mínima (MST) do grafo completo cujos pesos são as distâncias da tabela. Dijkstra e Ford-Fulkerson/Edmonds-Karp não servem: não há origem fixa nem fluxo, só conectar tudo pelo menor custo. Entre Kruskal e Prim, escolhi o Prim porque guarda na fila só um candidato por vértice (a menor aresta que o liga à árvore) e vai crescendo a partir de um vértice. O Kruskal ordena todas as arestas desde o início, e a tabela entrega `V(V-1)/2` arestas. Com grafo denso o Prim é melhor.

- **Instância pequena representada:** Exemplo 1 do enunciado, com 4 aldeias. Dentro do código as aldeias 1 a 4 são os vértices 0 a 3. A tabela lida é uma matriz de pesos do grafo completo:

  |   | 1 | 2 | 3 | 4 |
  |---|---|---|---|---|
  | 1 | 0 | 1 | 1 | 2 |
  | 2 | 1 | 0 | 2 | 3 |
  | 3 | 1 | 2 | 0 | 3 |
  | 4 | 2 | 3 | 3 | 0 |


- **Entrada e saída esperada:** a entrada é `N` e depois a tabela `N x N` de distâncias (diagonal 0, demais valores positivos, matriz simétrica). A saída são `N - 1` linhas `u v`, uma por estrada, com as aldeias numeradas de 1 a `N`. Qualquer solução com as estradas originais é aceita. No exemplo 1 a saída esperada é:

  ```
  1 2
  1 3
  1 4
  ```

  A aresta `{2,3}` (peso 2) fica de fora porque é a soma `1 + 1` do caminho `2-1-3`, não uma estrada. O Prim a partir da aldeia 1 escolhe `1-2`, `1-3` e `1-4`, que bate com a saída esperada.

- **Complexidade de pior caso:** o pior caso é o grafo completo, com `E = V²`.
  - **Tempo:** `O(V² log V)`. Cada aresta pode causar um `decreaseKey` no `IndexMinPQ`, que custa `O(log V)`, então `O(E log V)` com `E = V²`.
  - **Espaço:** `O(V²)`, porque a tabela de entrada e as listas de adjacência guardam as distâncias entre todos os pares. As estruturas do Prim (`dist`, `aresta`, `marcado` e o `IndexMinPQ`) usam só `O(V)`.
