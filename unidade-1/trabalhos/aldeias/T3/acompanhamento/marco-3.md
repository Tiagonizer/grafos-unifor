### Marco 3 — Rastreamento manual

Instância: 4 aldeias, numeradas de 1 a 4 no texto. Saída esperada: `1 2`, `2 3` e `2 4`.

```
4
0 2 3 5
2 0 1 3
3 1 0 4
5 3 4 0
```

Mapa original: `1-2` (2), `2-3` (1) e `2-4` (3). A tabela é a soma dos caminhos, por exemplo `d[1][3] = 2 + 1 = 3` e `d[1][4] = 2 + 3 = 5`.

- **Estruturas de dados e estados iniciais (algs4):**
  - `EdgeWeightedGraph`: grafo completo com as arestas `{1,2}=2`, `{1,3}=3`, `{1,4}=5`, `{2,3}=1`, `{2,4}=3`, `{3,4}=4`, cada uma guardada nas listas (`Bag`) dos dois extremos.
  - `LazyPrimMST`, em [lazy_prim_mst.py:46](../../../../algs4-py/algs4/lazy_prim_mst.py#L46). É a versão "preguiçosa" do Prim: a fila guarda **arestas**, e não vértices, e arestas que ficam inúteis não são removidas na hora, só descartadas quando saem da fila.

    | Estrutura | Papel | Estado inicial |
    |---|---|---|
    | `marked` | vértices já na árvore | `[F, F, F, F]` |
    | `pq` (`MinPQ`) | arestas candidatas, a de menor peso sai primeiro | vazia |
    | `mst` | arestas escolhidas (a resposta) | vazia |
    | `weight` | peso total da árvore | 0 |

  - A partir do vértice 1: `prim(g, 1)` começa chamando `visit(1)`.

- **Rastreamento das operações:** a fila é mostrada ordenada por peso (o heap interno guarda em outra ordem, mas sempre devolve a menor).

  | Passo | Operação | marked | fila (aresta e peso) | mst | weight |
  |---|---|---|---|---|---|
  | 0 | início | [F,F,F,F] | {} | [] | 0 |
  | 1 | `visit(1)`: marca 1 e insere `1-2`, `1-3`, `1-4` | [V,F,F,F] | {1-2(2), 1-3(3), 1-4(5)} | [] | 0 |
  | 2 | `del_min` → `1-2`; a aldeia 2 é nova, então entra na `mst`; `visit(2)` insere `2-3` e `2-4` | [V,V,F,F] | {2-3(1), 2-4(3), 1-3(3), 1-4(5)} | [1-2] | 2 |
  | 3 | `del_min` → `2-3`; a aldeia 3 é nova, entra na `mst`; `visit(3)` insere `3-4` | [V,V,V,F] | {2-4(3), 1-3(3), 3-4(4), 1-4(5)} | [1-2, 2-3] | 3 |
  | 4 | `del_min` → `2-4`; a aldeia 4 é nova, entra na `mst`; `visit(4)` não insere nada (vizinhos marcados) | [V,V,V,V] | {1-3(3), 3-4(4), 1-4(5)} | [1-2, 2-3, 2-4] | 6 |
  | 5 | `del_min` → `1-3`; as duas pontas já estão marcadas: **descartada** | [V,V,V,V] | {3-4(4), 1-4(5)} | [1-2, 2-3, 2-4] | 6 |
  | 6 | `del_min` → `3-4`: **descartada** | [V,V,V,V] | {1-4(5)} | [1-2, 2-3, 2-4] | 6 |
  | 7 | `del_min` → `1-4`: **descartada** | [V,V,V,V] | {} | [1-2, 2-3, 2-4] | 6 |

  Fila vazia, o algoritmo termina. A saída é a `mst`: `1 2`, `2 3`, `2 4` (peso total 6). Este rastreamento foi conferido rodando o `LazyPrimMST` do `algs4` sobre este grafo.

- **Justificativa das decisões e do resultado:**
  - **Passo 1:** só o vértice 1 está na árvore, então as três arestas que saem dele são as candidatas.
  - **Passo 2:** `1-2` tem o menor peso (2) e liga a árvore a uma aldeia nova, então entra. Ao visitar a 2, aparecem `2-3` (1) e `2-4` (3), que são **mais baratas** do que `1-3` (3) e `1-4` (5) para chegar nas mesmas aldeias. O Prim preguiçoso não troca nem altera `1-3` e `1-4`: deixa as duas na fila e confia no peso para que as novas saiam primeiro.
  - **Passos 3 e 4:** `2-3` (1) e `2-4` (3) saem antes de `1-3` (3) e `1-4` (5), e por isso ligam as aldeias 3 e 4. Em `2-4` há empate de peso com `1-3`. Qualquer uma que saísse primeiro daria o mesmo resultado, porque `1-3` seria descartada de qualquer forma.
  - **Passos 5 a 7:** `1-3`, `3-4` e `1-4` já estão obsoletas, pois as duas pontas de cada uma estão na árvore. Se entrassem, formariam ciclo. São descartadas, e é essa a "preguiça": a limpeza só acontece quando a aresta chega ao topo da fila.
  - **Arestas descartadas e estradas:** `1-3` (3) e `1-4` (5) repetem caminhos mais longos, `1-3` = `1-2` + `2-3` = 2 + 1 e `1-4` = `1-2` + `2-4` = 2 + 3. Uma aresta que não é estrada é sempre mais pesada que as estradas que ela substitui, então o Prim nunca a escolhe.
  - **Resultado:** as 3 arestas escolhidas ligam as 4 aldeias e são as estradas originais.

- **Etapa explicada no código algs4:** o laço principal de `LazyPrimMST.prim` ([lazy_prim_mst.py:56-69](../../../../algs4-py/algs4/lazy_prim_mst.py#L56-L69)), usado nos passos 2 a 7.

  ```python
  def prim(self, g, v):
      self.visit(g, v)                               # marca v e põe as arestas dele na fila
      while not self.pq.is_empty():
          e = self.pq.del_min()                      # aresta mais barata da fila
          v = e.either()
          w = e.other(v)                             # as duas pontas da aresta
          if self.marked[v] and self.marked[w]:
              continue                               # as duas já estão na árvore: obsoleta, descarta
          self.mst.append(e)                         # senão, entra na resposta
          self.weight += e.weight
          if not self.marked[v]:
              self.visit(g, v)                       # a ponta nova entra na árvore
          if not self.marked[w]:
              self.visit(g, w)
  ```

  No passo 2, `del_min` devolve `1-2`. `v` e `w` são as aldeias 1 e 2, e só a 1 está marcada, então o `continue` não dispara. A aresta vai para `mst`, `weight` passa a 2, e como `marked[2]` é falso o código chama `visit(2)`, que insere `2-3` e `2-4`. No passo 5, `del_min` devolve `1-3`: as aldeias 1 e 3 já estão marcadas, então o `continue` descarta a aresta sem alterar mais nada. Esse `if` é o que evita ciclos, e é o preço da versão preguiçosa: a fila pode guardar até `E` arestas, e não só `V` candidatos como no `IndexMinPQ`.
