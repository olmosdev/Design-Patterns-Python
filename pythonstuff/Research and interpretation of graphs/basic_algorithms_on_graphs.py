import heapq
import math

# -------------------------
# NODOS
# -------------------------

nodos = ["A","B","C","D","E","F"]

# posiciones para A*
pos = {
"A":(0,0),
"B":(2,1),
"C":(1,3),
"D":(4,3),
"E":(5,1),
"F":(6,4)
}

# -------------------------
# MATRIZ DE ADYACENCIA
# -------------------------

matriz = [
#  A  B  C  D  E  F
  [0, 4, 2, 0, 0, 0], # A
  [4, 0, 1, 5, 0, 0], # B
  [2, 1, 0, 8,10, 0], # C
  [0, 5, 8, 0, 2, 6], # D
  [0, 0,10, 2, 0, 3], # E
  [0, 0, 0, 6, 3, 0]  # F
]

# -------------------------
# LISTA DE ADYACENCIA
# -------------------------

lista_ady = {
"A":[("B",4),("C",2)],
"B":[("A",4),("C",1),("D",5)],
"C":[("A",2),("B",1),("D",8),("E",10)],
"D":[("B",5),("C",8),("E",2),("F",6)],
"E":[("C",10),("D",2),("F",3)],
"F":[("D",6),("E",3)]
}


# -------------------------
# IMPRIMIR MATRIZ
# -------------------------

def imprimir_matriz():

    print("\nMATRIZ DE ADYACENCIA\n")

    ancho = 4  # ancho fijo por columna

    # encabezado
    print("".ljust(ancho), end="")
    for n in nodos:
        print(f"{n:>{ancho}}", end="")
    print()

    # filas
    for i, fila in enumerate(matriz):

        print(f"{nodos[i]:>{ancho}}", end="")

        for v in fila:
            print(f"{v:>{ancho}}", end="")

        print()


# -------------------------
# LISTA ADYACENCIA
# -------------------------

def imprimir_lista():

    print("\nLISTA DE ADYACENCIA\n")

    for nodo,vecinos in lista_ady.items():
        print(nodo,"->",vecinos)


# -------------------------
# DIJKSTRA COMPLETO
# -------------------------

def dijkstra(origen):

    print("\nDIJKSTRA desde", origen)

    dist = {n:float("inf") for n in nodos}
    dist[origen] = 0

    pq = [(0,origen)]

    while pq:

        d,actual = heapq.heappop(pq)

        for vecino,peso in lista_ady[actual]:

            nueva = d + peso

            if nueva < dist[vecino]:

                dist[vecino] = nueva
                heapq.heappush(pq,(nueva,vecino))

    print("\nDistancias finales")

    for n in dist:
        print(origen,"->",n,"=",dist[n])


# -------------------------
# DIJKSTRA ORIGEN DESTINO
# -------------------------

def dijkstra_camino(origen,destino):

    print("\nDIJKSTRA CAMINO",origen,"→",destino)

    dist = {n:float("inf") for n in nodos}
    padre = {n:None for n in nodos}

    dist[origen] = 0

    pq = [(0,origen)]

    while pq:

        d,actual = heapq.heappop(pq)

        if actual == destino:
            break

        for vecino,peso in lista_ady[actual]:

            nueva = d + peso

            if nueva < dist[vecino]:

                dist[vecino] = nueva
                padre[vecino] = actual

                heapq.heappush(pq,(nueva,vecino))

    # reconstruir camino
    camino = []
    nodo = destino

    while nodo:
        camino.append(nodo)
        nodo = padre[nodo]

    camino.reverse()

    print("Camino:",camino)
    print("Costo:",dist[destino])


# -------------------------
# HEURISTICA A*
# -------------------------

def heuristica(a,b):

    x1,y1 = pos[a]
    x2,y2 = pos[b]

    return math.sqrt((x1-x2)**2 + (y1-y2)**2)


# -------------------------
# A*
# -------------------------

def a_star(origen,destino):

    print("\nA* CAMINO",origen,"→",destino)

    open_set = [(0,origen)]

    g = {n:float("inf") for n in nodos}
    f = {n:float("inf") for n in nodos}

    padre = {n:None for n in nodos}

    g[origen] = 0
    f[origen] = heuristica(origen,destino)

    while open_set:

        _,actual = heapq.heappop(open_set)

        if actual == destino:
            break

        for vecino,peso in lista_ady[actual]:

            temp_g = g[actual] + peso

            if temp_g < g[vecino]:

                padre[vecino] = actual
                g[vecino] = temp_g
                f[vecino] = temp_g + heuristica(vecino,destino)

                heapq.heappush(open_set,(f[vecino],vecino))

    camino = []
    nodo = destino

    while nodo:

        camino.append(nodo)
        nodo = padre[nodo]

    camino.reverse()

    print("Camino:",camino)
    print("Costo:",g[destino])


# -------------------------
# PRIM
# -------------------------

def prim():

    print("\nPRIM MST\n")

    visitados = set(["A"])
    edges = []

    for v,p in lista_ady["A"]:
        heapq.heappush(edges,(p,"A",v))

    mst = []
    costo = 0

    while edges:

        peso,u,v = heapq.heappop(edges)

        if v not in visitados:

            visitados.add(v)
            mst.append((u,v,peso))
            costo += peso

            for vecino,p in lista_ady[v]:

                if vecino not in visitados:
                    heapq.heappush(edges,(p,v,vecino))

    print("MST:",mst)
    print("Costo:",costo)


# -------------------------
# KRUSKAL
# -------------------------

class UnionFind:

    def __init__(self,nodos):

        self.padre = {n:n for n in nodos}

    def find(self,x):

        if self.padre[x] != x:
            self.padre[x] = self.find(self.padre[x])

        return self.padre[x]

    def union(self,a,b):

        pa = self.find(a)
        pb = self.find(b)

        if pa != pb:
            self.padre[pb] = pa
            return True

        return False


def kruskal():

    print("\nKRUSKAL MST\n")

    edges = []

    for u in lista_ady:
        for v,p in lista_ady[u]:

            if (v,u,p) not in edges:
                edges.append((u,v,p))

    edges.sort(key=lambda x:x[2])

    uf = UnionFind(nodos)

    mst = []
    costo = 0

    for u,v,p in edges:

        if uf.union(u,v):

            mst.append((u,v,p))
            costo += p

    print("MST:",mst)
    print("Costo:",costo)


# -------------------------
# EJECUCIÓN
# -------------------------

imprimir_matriz()
imprimir_lista()

dijkstra("A")

dijkstra_camino("A","F")

a_star("A","F")

prim()

kruskal()