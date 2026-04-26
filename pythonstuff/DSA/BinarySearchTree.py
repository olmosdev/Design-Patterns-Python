from collections import deque

# ==============================================================================
# I. CLASE DEL NODO BST
# ==============================================================================

class BSTNode:
    """Representa un nodo en un Árbol Binario de Búsqueda (BST)."""
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

# ==============================================================================
# II. CLASE DEL ÁRBOL BINARIO DE BÚSQUEDA (BST)
# ==============================================================================

class BinarySearchTree:
    def __init__(self):
        self.root = None

    # --- Métodos Fundamentales (Insertar, Buscar, Eliminar) ---
    # ... (Se omiten por brevedad, pero se incluyen en el código final)

    # Métodos auxiliares y de implementación (insert, search, delete)
    def _get_min_value_node(self, node):
        current = node
        while current.left is not None:
            current = current.left
        return current

    def insert(self, data):
        if self.root is None: self.root = BSTNode(data)
        else: self._insert_recursively(self.root, data)

    def _insert_recursively(self, current_node, data):
        if data < current_node.data:
            if current_node.left is None: current_node.left = BSTNode(data)
            else: self._insert_recursively(current_node.left, data)
        elif data > current_node.data:
            if current_node.right is None: current_node.right = BSTNode(data)
            else: self._insert_recursively(current_node.right, data)

    def search(self, data):
        return self._search_recursively(self.root, data) is not None

    def _search_recursively(self, current_node, data):
        if current_node is None or current_node.data == data: return current_node
        if data < current_node.data: return self._search_recursively(current_node.left, data)
        else: return self._search_recursively(current_node.right, data)

    def delete(self, data):
        self.root = self._delete_recursively(self.root, data)
        
    def _delete_recursively(self, node, data):
        if node is None: return node
        if data < node.data:
            node.left = self._delete_recursively(node.left, data)
        elif data > node.data:
            node.right = self._delete_recursively(node.right, data)
        else:
            if node.left is None: return node.right
            elif node.right is None: return node.left
            temp = self._get_min_value_node(node.right)
            node.data = temp.data 
            node.right = self._delete_recursively(node.right, temp.data)
        return node
    
    # --- Recorridos DFS (Pre-order, In-order, Post-order) ---
    # ... (Se omiten por brevedad, pero se incluyen en el código final)
    
    def pre_order(self):
        print("Pre-order:", end=" "); self._pre_order_recursively(self.root); print()
    def _pre_order_recursively(self, node):
        if node: print(node.data, end=" "); self._pre_order_recursively(node.left); self._pre_order_recursively(node.right)

    def in_order(self):
        print("In-order:", end=" "); self._in_order_recursively(self.root); print()
    def _in_order_recursively(self, node):
        if node: self._in_order_recursively(node.left); print(node.data, end=" "); self._in_order_recursively(node.right)

    def post_order(self):
        print("Post-order:", end=" "); self._post_order_recursively(self.root); print()
    def _post_order_recursively(self, node):
        if node: self._post_order_recursively(node.left); self._post_order_recursively(node.right); print(node.data, end=" ")
        
    # 🌟 NUEVO MÉTODO: RECORRIDO BFS (LEVEL ORDER) 🌟
    def level_order(self):
        """
        Recorrido en Amplitud (BFS) / Nivel por Nivel.
        Utiliza una Cola (deque) de forma iterativa.
        """
        print("Level-order (BFS):", end=" ")
        if self.root is None:
            print()
            return

        queue = deque([self.root])

        while queue:
            current_node = queue.popleft() # 1. Sacar el nodo del frente
            print(current_node.data, end=" ") # 2. Visitar/Procesar

            # 3. Añadir sus hijos (Izquierdo y Derecho) a la cola para el siguiente nivel
            if current_node.left:
                queue.append(current_node.left)
            if current_node.right:
                queue.append(current_node.right)
        print()

    # --- Impresión de Grafo BST ---

    def print_tree(self):
        print("\n--- Estructura del BST (Modo Grafo) ---")
        self._print_tree_recursively(self.root)
        print("------------------------------------------")

    def _print_tree_recursively(self, node, prefix="", is_left=False):
        if node is not None:
            self._print_tree_recursively(node.right, prefix + ("|   " if is_left else "    "), False)
            connector = "└── " if is_left else "┌── "
            print(prefix + connector + str(node.data))
            self._print_tree_recursively(node.left, prefix + ("    " if is_left else "|   "), True)

# ==============================================================================
# III. DEMOSTRACIÓN DEL CÓDIGO Y BFS
# ==============================================================================

if __name__ == '__main__':
    print("DEMOSTRACIÓN DEL BST con BFS 🌟")
    
    bst = BinarySearchTree()
    valores = [50, 30, 70, 20, 40, 60, 80]
    for val in valores:
        bst.insert(val)
        
    # Estructura:
    #        50
    #       /  \
    #      30  70
    #     / \ / \
    #    20 40 60 80
        
    bst.print_tree()
    
    print("\n--- Recorridos ---")
    
    # Recorridos DFS
    bst.pre_order()
    bst.in_order() 
    bst.post_order()
    
    # Recorrido BFS (Level Order)
    bst.level_order() 
    # Salida esperada (Nivel 0, 1, 2): 50 30 70 20 40 60 80