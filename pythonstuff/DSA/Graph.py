import heapq
from collections import defaultdict, deque

# ==============================================================================
# I. CLASE PRINCIPAL: GRAPH (Grafo con Pesos)
# ==============================================================================

class WeightedGraph:
    """Implementación de un grafo no dirigido ponderado."""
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

    # --- 1. DIJKSTRA (Calcula Distancias y Predecesores a TODOS los Nodos) ---
    
    def dijkstra(self, start_node):
        """
        Encuentra la distancia más corta y el predecesor desde start_node a TODOS los nodos.
        
        :return: Tupla de (distancias_minimas, nodos_predecesores)
        """
        if start_node not in self.nodes:
            raise ValueError("Error: Nodo de inicio no existe.")
            
        distances = {node: float('inf') for node in self.nodes}
        previous_nodes = {node: None for node in self.nodes}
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
                    previous_nodes[neighbor] = current_node
                    heapq.heappush(priority_queue, (distance, neighbor))

        return distances, previous_nodes
    
    # --- MÉTODO PARA OBTENER RUTA Y DISTANCIA MÍNIMA ENTRE DOS NODOS ---
    
    def get_shortest_path(self, start_node, end_node):
        """Reconstruye la ruta más corta entre start_node y end_node."""
        if start_node not in self.nodes or end_node not in self.nodes:
            return float('inf'), []

        distances, previous_nodes = self.dijkstra(start_node)
        
        path = deque()
        current = end_node
        
        while current is not None and current in previous_nodes:
            path.appendleft(current)
            if current == start_node:
                break
            current = previous_nodes[current]
            
        if path and path[0] == start_node:
            min_distance = distances[end_node]
            return min_distance, list(path)
        else:
            return float('inf'), []

    # --- 2. PRIM (ÁRBOL DE EXPANSIÓN MÍNIMA - MST) ---

    def prim_mst(self, start_node):
        """Encuentra el Árbol de Expansión Mínima (MST) usando Prim."""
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
        """Encuentra el Árbol de Expansión Mínima (MST) usando Kruskal."""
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
# III. CASO DE USO UNIFICADO (Incluye ambos casos de Dijkstra)
# ==============================================================================

if __name__ == '__main__':
    
    print("=== DEMOSTRACIÓN DE ALGORITMOS DE GRAFOS ===")
    g = WeightedGraph()
    
    # Grafo de Ejemplo
    g.add_edge('A', 'B', 4)
    g.add_edge('A', 'C', 2)
    g.add_edge('B', 'E', 3)
    g.add_edge('C', 'D', 2)
    g.add_edge('C', 'F', 4)
    g.add_edge('D', 'E', 3)
    g.add_edge('D', 'F', 1)
    g.add_edge('E', 'Z', 1)
    g.add_edge('F', 'Z', 2)

    g.print_graph()
    
    start_node = 'A'

    # ----------------------------------------------------
    # CASO 1: DIJKSTRA - Distancias Mínimas a TODOS los Nodos (Uso General) 🗺️
    # ----------------------------------------------------
    distances_all, _ = g.dijkstra(start_node)
    
    print(f"\n--- 1. DIJKSTRA: Distancias Mínimas desde '{start_node}' a TODOS ---")
    print(distances_all)
    # Resultado esperado: {'A': 0, 'C': 2, 'D': 4, 'F': 5, 'Z': 7, 'B': 4, 'E': 7}
    
    # ----------------------------------------------------
    # CASO 2: DIJKSTRA - Ruta y Distancia Mínima Específica (A -> D) 📍
    # ----------------------------------------------------
    end_node_d = 'D'
    distance_d, path_d = g.get_shortest_path(start_node, end_node_d)
    
    print(f"\n--- 2. DIJKSTRA: RUTA MÍNIMA de '{start_node}' a '{end_node_d}' ---")
    
    if distance_d != float('inf'):
        print(f"Distancia Mínima Encontrada: {distance_d}")
        print(f"Ruta Más Corta: {' -> '.join(path_d)}")
        # Ruta esperada: A -> C -> D (Costo 2 + 2 = 4)
    else:
        print(f"El nodo '{end_node_d}' es inalcanzable desde '{start_node}'.")

    # ----------------------------------------------------
    # CASO 3: DIJKSTRA - Ruta y Distancia Mínima Específica (A -> Z) 🛣️
    # ----------------------------------------------------
    end_node_z = 'Z'
    distance_z, path_z = g.get_shortest_path(start_node, end_node_z)
    
    print(f"\n--- 3. DIJKSTRA: RUTA MÍNIMA de '{start_node}' a '{end_node_z}' ---")
    
    if distance_z != float('inf'):
        print(f"Distancia Mínima Encontrada: {distance_z}")
        print(f"Ruta Más Corta: {' -> '.join(path_z)}")
        # Ruta esperada: A -> C -> D -> F -> Z (Costo 2+2+1+2 = 7)
    else:
        print(f"El nodo '{end_node_z}' es inalcanzable desde '{start_node}'.")
        
    # ----------------------------------------------------
    # CASO 4: PRIM - Árbol de Expansión Mínima (MST) 🌳
    # ----------------------------------------------------
    print("\n--- 4. PRIM: ÁRBOL DE EXPANSIÓN MÍNIMA (MST) ---")
    mst_prim, cost_prim = g.prim_mst('A')
    print(f"Aristas del MST (Prim): {mst_prim}")
    print(f"Costo Total del MST (Prim): {cost_prim}")
    
    # ----------------------------------------------------
    # CASO 5: KRUSKAL - Árbol de Expansión Mínima (MST) ⛓️
    # ----------------------------------------------------
    print("\n--- 5. KRUSKAL: ÁRBOL DE EXPANSIÓN MÍNIMA (MST) ---")
    mst_kruskal, cost_kruskal = g.kruskal_mst()
    print(f"Aristas del MST (Kruskal): {mst_kruskal}")
    print(f"Costo Total del MST (Kruskal): {cost_kruskal}")