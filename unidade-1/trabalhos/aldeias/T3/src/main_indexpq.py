# T3 - Aldeias: MST com PrimMST + IndexMinPQ do algs4 (versao com fila otimizada).
# Classes copiadas do algs4-py; so as alteradas tem comentario "ADAPTADO".

import sys


class Edge:
    def __init__(self, v, w, weight):
        self.v = v
        self.w = w
        self.weight = weight

    def either(self):
        return self.v

    def other(self, v):
        if v == self.v:
            return self.w
        elif v == self.w:
            return self.v
        else:
            raise Exception("invalid edge")


class IndexMinPQ:

    def __init__(self, n):
        self.pq = []
        self.qp = [-1] * n
        self.keys = [None] * n

    def insert(self, i, item):
        self.pq.append(i)
        n = len(self.pq) - 1
        self.qp[i] = n
        self.keys[i] = item 
        self.swim(n)

    # ADAPTADO: no original so o insert atualizava o qp. Aqui o qp tambem e
    # atualizado a cada troca (swap), senao o decrease_key olhava a posicao errada.
    def swap(self, a, b):
        self.pq[a], self.pq[b] = self.pq[b], self.pq[a]
        self.qp[self.pq[a]] = a
        self.qp[self.pq[b]] = b

    # ADAPTADO: o original fazia "index in self.keys" (busca na lista e
    # compara o indice com pesos). Agora olha o qp, que e direto.
    def contains(self, index):
        return self.qp[index] != -1

    def decrease_key(self, i, key):
        if self.keys[i] <= key:
            raise Exception("calling decrease key with invalid value")
        self.keys[i] = key
        self.swim(self.qp[i])

    def greater(self, i, j):
        return self.keys[self.pq[i]] > self.keys[self.pq[j]]

    def min(self):
        return self.keys[self.pq[0]]

    # ADAPTADO: usa swap e pop() no lugar de self.pq[:-1] (que copiava a lista).
    def del_min(self):
        m = self.pq[0]
        self.swap(0, len(self.pq) - 1)
        self.pq.pop()
        self.sink(0)
        self.qp[m] = -1
        return m

    def is_empty(self):
        return not self.pq

    def size(self):
        return len(self.pq)

    # ADAPTADO: troca feita pelo swap (para manter o qp certo).
    def swim(self, k):
        while k > 0 and self.greater((k - 1) // 2, k):
            self.swap(k, (k - 1) // 2)
            k = (k - 1) // 2

    # ADAPTADO: troca feita pelo swap (para manter o qp certo).
    def sink(self, k):
        N = len(self.pq)

        while 2 * k + 1 <= N - 1:
            j = 2 * k + 1
            if j < N - 1 and self.greater(j, j + 1):
                j += 1

            if not self.greater(k, j):
                break

            self.swap(k, j)
            k = j


# ADAPTADO: o original recebe um EdgeWeightedGraph com objetos Edge. O grafo
# completo tem V*(V-1)/2 arestas e guardar um Edge para cada uma estourou a
# memoria no Kattis. Aqui o Prim recebe a propria matriz de distancias (g[v][w]
# e o peso da aresta v-w). O edgeTo guarda um Edge, mas so para o melhor
# candidato de cada vertice (no maximo V vivos), nao um por par.
class PrimMST:
    def __init__(self, g, n):
        self.n = n
        self.edgeTo = [None for _ in range(n)]
        self.distTo = [float("inf") for _ in range(n)]
        self.marked = [False for _ in range(n)]
        self.pq = IndexMinPQ(n)

        for v in range(n):
            if not self.marked[v]:
                self.prim(g, v)

    def prim(self, g, s):
        self.distTo[s] = 0
        self.pq.insert(s, self.distTo[s])
        while not self.pq.is_empty():
            v = self.pq.del_min()
            self.visit(g, v)

    def visit(self, g, v):
        self.marked[v] = True
        linha = g[v]
        for w in range(self.n):  # no grafo completo todo vertice e vizinho
            if self.marked[w]:
                continue
            if linha[w] < self.distTo[w]:
                self.distTo[w] = linha[w]
                self.edgeTo[w] = Edge(v, w, linha[w])
                if self.pq.contains(w):
                    self.pq.decrease_key(w, self.distTo[w])
                else:
                    self.pq.insert(w, self.distTo[w])

    def edges(self):
        return [e for e in self.edgeTo if e is not None]


# Parte nova (nao e do algs4): leitura da entrada e saida
def main():
    entrada = sys.stdin.buffer
    n = int(entrada.readline())

    # ADAPTADO: a matriz fica como lista de linhas (listas de int) em vez de
    # virar lista de adjacencia de Edge.
    # Aldeia i vira vertice i-1; na saida soma 1.
    g = []
    for i in range(n):
        g.append([int(x) for x in entrada.readline().split()])

    mst = PrimMST(g, n)

    saida = []
    for e in mst.edges():
        u = e.either()
        saida.append("%d %d" % (u + 1, e.other(u) + 1))
    if saida:
        print("\n".join(saida))


if __name__ == '__main__':
    main()
