import heapq
from collections import defaultdict, deque

# ==============================================================================
# I. CLASE PRINCIPAL: GRAPH (Grafo con Pesos)
# ==============================================================================

class WeightedGraph:
    """
    Implementación de un grafo con pesos usando una lista de adyacencia.
    """
    def __init__(self):
        self.adj = defaultdict(list)
        self.nodes = set()

    def add_node(self, node):
        self.nodes.add(node)

    def add_edge(self, u, v, weight, directed=False):
        self.add_node(u)
        self.add_node(v)
        
        self.adj[u].append((v, weight))
        
        if not directed:
            self.adj[v].append((u, weight))

    def print_graph(self):
        """Imprime la lista de adyacencia con los pesos."""
        print("--- Lista de Adyacencia Ponderada ---")
        for node in sorted(list(self.nodes)):
            neighbors = [(neighbor, weight) for neighbor, weight in self.adj[node]]
            print(f"Nodo {node}: {neighbors}")

    # ==========================================================================
    # II. ALGORITMOS CLÁSICOS DE GRAFOS
    # ==========================================================================

    # --- 1. DIJKSTRA (MODIFICADO para PREDECESORES) ---
    
    def dijkstra(self, start_node):
        """
        Encuentra la ruta más corta desde un nodo fuente. Almacena predecesores.
        
        :return: Tupla de (distancias_minimas, nodos_predecesores)
        """
        if start_node not in self.nodes:
            raise ValueError("Error: Nodo de inicio no existe.")
            
        distances = {node: float('inf') for node in self.nodes}
        previous_nodes = {node: None for node in self.nodes} # AÑADIDO
        distances[start_node] = 0
        priority_queue = [(0, start_node)]

        while priority_queue:
            current_distance, current_node = heapq.heappop(priority_queue)

            if current_distance > distances[current_node]:
                continue

            for neighbor, weight in self.adj[current_node]:
                distance = current_distance + weight

                if distance < distances[neighbor]:
                    distances[neighbor] = distance
                    previous_nodes[neighbor] = current_node # Actualiza predecesor
                    heapq.heappush(priority_queue, (distance, neighbor))

        return distances, previous_nodes
    
    # --- MÉTODO AÑADIDO: RECONSTRUCCIÓN DE RUTA ---
    
    def get_shortest_path(self, start_node, end_node):
        """
        Calcula la distancia y reconstruye la ruta más corta entre dos nodos.
        
        :return: Tupla de (distancia_minima, lista_de_nodos_en_ruta)
        """
        if start_node not in self.nodes or end_node not in self.nodes:
            return float('inf'), []

        # 1. Ejecutar Dijkstra para obtener distancias y predecesores
        distances, previous_nodes = self.dijkstra(start_node)
        
        # 2. Reconstruir la ruta
        path = deque()
        current = end_node
        
        # Retroceder desde el nodo final usando los predecesores
        while current is not None:
            path.appendleft(current)
            # Detener si llegamos al inicio o si el predecesor es None
            if current == start_node:
                break
            current = previous_nodes[current]
            
        # Si la ruta no llega al inicio, significa que es inalcanzable
        if path and path[0] == start_node:
            min_distance = distances[end_node]
            return min_distance, list(path)
        else:
            return float('inf'), []

    # --- 2. PRIM: ÁRBOL DE EXPANSIÓN MÍNIMA (MST) ---

    def prim_mst(self, start_node):
        if start_node not in self.nodes:
            raise ValueError("Error: Nodo de inicio no existe.")
        
        mst_edges = []
        min_cost = 0
        visited = {start_node}
        priority_queue = []

        for neighbor, weight in self.adj[start_node]:
            heapq.heappush(priority_queue, (weight, start_node, neighbor))

        while priority_queue and len(visited) < len(self.nodes):
            weight, u, v = heapq.heappop(priority_queue)

            if v in visited:
                continue

            visited.add(v)
            mst_edges.append((u, v, weight))
            min_cost += weight

            for next_neighbor, next_weight in self.adj[v]:
                if next_neighbor not in visited:
                    heapq.heappush(priority_queue, (next_weight, v, next_neighbor))

        return mst_edges, min_cost

    # --- 3. KRUSKAL: ÁRBOL DE EXPANSIÓN MÍNIMA (MST) ---
    
    class DisjointSet:
        def __init__(self, nodes):
            self.parent = {node: node for node in nodes}
            self.rank = {node: 0 for node in nodes}

        def find(self, i):
            if self.parent[i] == i: return i
            self.parent[i] = self.find(self.parent[i])
            return self.parent[i]

        def union(self, i, j):
            root_i = self.find(i)
            root_j = self.find(j)

            if root_i != root_j:
                if self.rank[root_i] < self.rank[root_j]:
                    self.parent[root_i] = root_j
                elif self.rank[root_i] > self.rank[root_j]:
                    self.parent[root_j] = root_i
                else:
                    self.parent[root_j] = root_i
                    self.rank[root_i] += 1
                return True
            return False

    def kruskal_mst(self):
        all_edges = []
        for u in self.nodes:
            for v, weight in self.adj[u]:
                if u < v: 
                    all_edges.append((weight, u, v))
        
        all_edges.sort()

        ds = self.DisjointSet(self.nodes)
        mst_edges = []
        min_cost = 0

        for weight, u, v in all_edges:
            if ds.find(u) != ds.find(v):
                ds.union(u, v)
                mst_edges.append((u, v, weight))
                min_cost += weight
                
                if len(mst_edges) == len(self.nodes) - 1:
                    break

        return mst_edges, min_cost

# ==============================================================================
# III. CASO DE USO: DISTANCIA MÍNIMA ENTRE DOS NODOS
# ==============================================================================

if __name__ == '__main__':
    
    print("=== DEMOSTRACIÓN DE RUTA Y DISTANCIA MÍNIMA ===")
    g = WeightedGraph()
    
    # Grafo de Ejemplo: A (Inicio) a Z (Fin)
    g.add_edge('A', 'B', 4)
    g.add_edge('A', 'C', 2)
    g.add_edge('B', 'E', 3)
    g.add_edge('C', 'D', 2)
    g.add_edge('C', 'F', 4)
    g.add_edge('D', 'E', 3)
    g.add_edge('D', 'F', 1) # Ruta C-D-F-Z (2+1+2=5)
    g.add_edge('E', 'Z', 1) # Ruta A-B-E-Z (4+3+1=8)
    g.add_edge('F', 'Z', 2) # Ruta A-C-D-F-Z (2+2+1+2=7)
    
    g.print_graph()
    
    # ----------------------------------------------------
    # Búsqueda de la ruta más corta: A -> Z
    # ----------------------------------------------------
    start_node = 'A'
    end_node = 'Z'
    
    distance, path = g.get_shortest_path(start_node, end_node)
    
    print(f"\nBuscando ruta mínima de '{start_node}' a '{end_node}'...")
    
    if distance != float('inf'):
        print(f"Distancia Mínima Encontrada: {distance}")
        print(f"Ruta Más Corta: {' -> '.join(path)}")
        # La ruta más corta es: A -> C -> D -> F -> Z (costo 2+2+1+2 = 7)
    else:
        print(f"El nodo '{end_node}' es inalcanzable desde '{start_node}'.")