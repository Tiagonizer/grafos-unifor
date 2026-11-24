### Marco 1 — Formulação

- **Problema em linguagem própria:** existe uma região com várias aldeias ligadas por estradas de mão dupla, e foram construídas só as estradas necessárias para que toda aldeia alcance todas as outras. O mapa se perdeu, mas a tabela com a menor distância entre cada par de aldeias ainda existe. A tarefa é reconstruir o mapa (quais estradas existem) a partir da tabela.

- **Entrada:** `N`, o número de aldeias, e depois `N` linhas com `N` inteiros cada. O inteiro `j` da linha `i` é a distância da aldeia `i` até a aldeia `j`.

- **Saída:** `N - 1` linhas `u v`, cada uma indicando que existe uma estrada entre as aldeias `u` e `v` (numeradas de 1 a `N`). Qualquer solução com o conjunto original de estradas é aceita.

- **Objetivo:** encontrar o conjunto de estradas que conecta todas as aldeias e é consistente com a tabela. Como só foi construído o mínimo de estradas, o mapa é uma árvore (conexo e sem ciclos, por isso `N - 1` arestas).

- **Restrições:**
  - a diagonal é 0 e os demais valores são positivos;
  - a tabela é simétrica (`d[i][j] == d[j][i]`);
  - os valores são as distâncias pelo menor caminho, ou seja, a soma dos comprimentos das estradas desse caminho;
  - os limites de `N` e das distâncias são os do enunciado.

- **Modelagem em grafo:**
  - **Vértices:** as aldeias, de 1 a `N`.
  - **Arestas:** as estradas. Um grafo completo com uma aresta para cada par de aldeias é montado a partir da tabela, e o mapa original é um subconjunto dessas arestas.
  - **Direção:** não dirigido, já que as estradas são de mão dupla e a tabela é simétrica.
  - **Pesos:** o peso da aresta `u-v` é a distância `d[u][v]` da tabela. Não há capacidades.

- **Família do problema:** árvore geradora mínima (MST). Uma estrada que existe de fato é o caminho mais curto entre as suas duas aldeias, e uma aresta que só repete um caminho mais longo (como `{2,3}` = 1 + 1 no exemplo 1) não é estrada. Por isso o mapa é a árvore geradora de menor peso do grafo completo. Não é caminho mínimo, porque não há origem e destino, e não é fluxo, porque não há capacidades.
