from collections import deque

# Definimos un grafo simple
# A es la raíz, tiene hijos B y C, etc.
grafo = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F'],
    'D': [],
    'E': [],
    'F': []
}

def demo_dfs(grafo, nodo_inicio):
    visitados = []
    pila = [nodo_inicio] # DFS usa una PILA (Stack)

    while pila:
        nodo = pila.pop() # Saca el ÚLTIMO en entrar (LIFO)
        print(f"Nodo: {nodo}")
        if nodo not in visitados:
            visitados.append(nodo)
            print(f"Visitados: {visitados}")
            # Agregamos vecinos a la pila
            pila.extend(grafo[nodo])
            print(f"Pila: {pila}")
    return visitados

def demo_bfs(grafo, nodo_inicio):
    visitados = []
    cola = deque([nodo_inicio]) # BFS usa una COLA (Queue)

    while cola:
        nodo = cola.popleft() # Saca el PRIMERO en entrar (FIFO)
        print(f"Nodo: {nodo}")
        if nodo not in visitados:
            visitados.append(nodo)
            print(f"Visitados: {visitados}")
            # Agregamos vecinos a la cola
            cola.extend(grafo[nodo])
            print(f"Pila: {cola}")
    return visitados

# Ejecución y Visualización
print("--- ORDEN DE VISITA ---")
print(f"DFS (Profundidad): {' -> '.join(demo_dfs(grafo, 'A'))}")
print(f"BFS (Anchura):     {' -> '.join(demo_bfs(grafo, 'A'))}")