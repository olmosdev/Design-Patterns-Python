from collections import deque

class Node:
    """
    Representa un nodo en un árbol general.
    Cada nodo tiene un valor (data) y una lista de sus hijos (children).
    """
    def __init__(self, data):
        self.data = data
        self.children = []

    def add_child(self, child_node):
        """Añade un nodo hijo."""
        self.children.append(child_node)

    def __str__(self):
        """Representación en string."""
        return str(self.data)
    
# --- Función para Imprimir la Estructura del Árbol ---

def print_tree_structure(node, prefix="", is_last=True):
    """
    Imprime la estructura del árbol de forma jerárquica (modo grafo).
    
    :param node: El nodo actual a imprimir.
    :param prefix: El prefijo de la línea actual (indenta y muestra las ramas).
    :param is_last: True si este nodo es el último hijo de su padre.
    """
    if node is None:
        return

    # Símbolos a usar
    connector = "└── " if is_last else "├── "
    
    # Imprime el nodo actual con su prefijo y conector
    print(prefix + connector + str(node.data))

    # Prepara el nuevo prefijo para los hijos
    # Si el nodo actual NO es el último hijo, usa '|   ' para la línea vertical
    # Si el nodo actual ES el último hijo, usa '    ' (espacio)
    new_prefix = prefix + ("    " if is_last else "│   ")

    # Recorre los hijos (DFS)
    num_children = len(node.children)
    for i, child in enumerate(node.children):
        # Determina si el hijo actual es el último de su propia lista
        child_is_last = (i == num_children - 1)
        print_tree_structure(child, new_prefix, child_is_last)

# --- Funciones de Recorrido y Búsqueda ---

def traverse_dfs_pre_order(node):
    """
    Recorrido en Profundidad (DFS) - Pre-orden: Raíz -> Hijos.
    Utiliza recursión.
    """
    if node is None:
        return
        
    print(node.data, end=" ")
    
    for child in node.children:
        traverse_dfs_pre_order(child)

def traverse_bfs(root_node):
    """
    Recorrido en Amplitud (BFS): Nivel por Nivel.
    Utiliza una cola (deque) de forma iterativa.
    """
    if root_node is None:
        return
        
    queue = deque([root_node])
    
    while queue:
        current_node = queue.popleft()
        
        print(current_node.data, end=" ")
        
        # Añade todos sus hijos a la cola
        for child in current_node.children:
            queue.append(child)

def search_node(node, target_data):
    """
    Busca un valor específico en el árbol usando DFS.
    Retorna True si lo encuentra, False si no.
    """
    if node is None:
        return False
        
    if node.data == target_data:
        return True
        
    for child in node.children:
        if search_node(child, target_data):
            return True
            
    return False

# --- Casos de Ejemplo ---

print("=== 1. Construcción del Árbol ===")

# Nodos
root = Node("A")
b = Node("B")
c = Node("C")
d = Node("D")
e = Node("E")
f = Node("F")
g = Node("G")
h = Node("H")

# Estructura jerárquica:
#      A
#     / \
#    B   C
#   /|\  |
#  D E F G
#      |
#      H

# Nivel 1
root.add_child(b)
root.add_child(c)

# Nivel 2 (Hijos de B)
b.add_child(d)
b.add_child(e)
b.add_child(f)

# Nivel 2 (Hijos de C)
c.add_child(g)

# Nivel 3 (Hijos de F)
f.add_child(h)

print("Árbol construido con la raíz 'A'.")

print("\n=== 1. Estructura del Árbol (Modo Grafo) ===")
print_tree_structure(root)
print("---------------------------------------------")

print("\n=== 2. Recorridos ===")

print("Recorrido DFS (Pre-orden):")
traverse_dfs_pre_order(root)
# Salida esperada (Raíz -> Hijos): A B D E F H C G
print("\n")

print("Recorrido BFS (Amplitud - Nivel por Nivel):")
traverse_bfs(root)
# Salida esperada (Nivel 0, 1, 2, 3): A B C D E F G H
print("\n")

print("\n=== 3. Búsqueda ===")

print(f"Búsqueda de 'E': {search_node(root, 'E')}") # True
print(f"Búsqueda de 'X': {search_node(root, 'X')}") # False