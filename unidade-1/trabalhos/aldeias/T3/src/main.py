# T3 - Aldeias: MST do grafo completo (pesos = tabela) com LazyPrimMST do algs4.
# Classes copiadas do algs4-py; so as alteradas tem comentario "ADAPTADO".

import sys
from collections import deque


class Node:

    def __init__(self, item, next_node):
        self.item = item
        self.next = next_node


class LinkIterator:

    def __init__(self, current):
        self.current = current

    def __iter__(self):
        return self

    def __next__(self):
        if self.current is None:
            raise StopIteration()
        else:
            item = self.current.item
            self.current = self.current.next
            return item


class Bag:

    def __init__(self):
        self.first = None
        self.n = 0

    def __iter__(self):
        return LinkIterator(self.first)

    def size(self):
        return self.n

    def is_empty(self):
        return self.first is None

    def add(self, item):
        oldfirst = self.first
        self.first = Node(item, oldfirst)
        self.n += 1


class Edge:
    def __init__(self, v, w, weight):
        self.v = v
        self.w = w
        self.weight = weight

    def __lt__(self, other):
        return self.weight < other.weight

    def __gt__(self, other):
        return self.weight > other.weight

    def either(self):
        return self.v

    def other(self, v):
        if v == self.v:
            return self.w
        elif v == self.w:
            return self.v
        else:
            raise Exception("invalid edge")


class EdgeWeightedGraph:
    # tirei o construtor que le de arquivo; a entrada aqui e uma
    # matriz (ver le_grafo).
    def __init__(self, v=0):
        self.V = v
        self.E = 0
        self.adj = [Bag() for _ in range(self.V)]

    def add_edge(self, e):
        v = e.either()
        w = e.other(v)
        self.adj[v].add(e)
        self.adj[w].add(e)
        self.E += 1


class MinPQ:

    def __init__(self):
        self.pq = []

    def insert(self, v):
        self.pq.append(v)
        self.swim(len(self.pq) - 1)

    def min(self):
        return self.pq[0]

    # pop() no lugar de self.pq[:-1], que copiava a lista toda.
    def del_min(self):
        m = self.pq[0]
        self.pq[0], self.pq[-1] = self.pq[-1], self.pq[0]
        self.pq.pop()
        self.sink(0)
        return m

    def is_empty(self):
        return not self.pq

    def size(self):
        return len(self.pq)

    def swim(self, k):
        while k > 0 and self.pq[(k - 1) // 2] > self.pq[k]:
            self.pq[k], self.pq[
                (k - 1) // 2] = self.pq[(k - 1) // 2], self.pq[k]
            k = (k - 1) // 2

    def sink(self, k):
        N = len(self.pq)

        while 2 * k + 1 <= N - 1:
            j = 2 * k + 1
            if j < N - 1 and self.pq[j] > self.pq[j + 1]:
                j += 1

            if not self.pq[j] < self.pq[k]:
                break

            self.pq[k], self.pq[j] = self.pq[j], self.pq[k]
            k = j


class LazyPrimMST:
    def __init__(self, g):
        self.marked = [False for _ in range(g.V)]
        self.pq = MinPQ()
        self.mst = deque()
        self.weight = 0

        for v in range(g.V):
            if not self.marked[v]:
                self.prim(g, v)

    def prim(self, g, v):
        self.visit(g, v)
        while not self.pq.is_empty():
            e = self.pq.del_min()
            v = e.either()
            w = e.other(v)
            if self.marked[v] and self.marked[w]:
                continue
            self.mst.append(e)
            self.weight += e.weight
            if not self.marked[v]:
                self.visit(g, v)
            if not self.marked[w]:
                self.visit(g, w)

    def visit(self, g, v):
        self.marked[v] = True
        for e in g.adj[v]:
            if not self.marked[e.other(v)]:
                self.pq.insert(e)

    def edges(self):
        return self.mst


# Parte nova (nao e do algs4): leitura da entrada e saida
def le_grafo(dados):
    n = int(dados[0])
    g = EdgeWeightedGraph(n)

    # matriz n x n vira lista de arestas (so i < j, pois a matriz
    # e simetrica). Aldeia i vira vertice i-1; na saida soma 1.
    for i in range(n):
        for j in range(i + 1, n):
            peso = int(dados[1 + i * n + j])
            g.add_edge(Edge(i, j, peso))
    return g


def main():
    dados = sys.stdin.buffer.read().split()
    g = le_grafo(dados)

    mst = LazyPrimMST(g)

    saida = []
    for e in mst.edges():
        u = e.either()
        v = e.other(u)
        saida.append("%d %d" % (u + 1, v + 1))
    if saida:
        print("\n".join(saida))


if __name__ == '__main__':
    main()
