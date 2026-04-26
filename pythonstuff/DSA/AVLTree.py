from collections import deque

class AVLNode:
    """Representa un nodo en un Árbol AVL, incluye la altura para el balanceo."""
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None
        self.height = 1

class AVLTree:
    def __init__(self):
        self.root = None
    
    # --- MÉTODOS AUXILIARES Y ROTACIONES ---

    def _get_height(self, node):
        """Retorna la altura de un nodo (0 si es None)."""
        if not node: return 0
        return node.height

    def _get_balance(self, node):
        """Calcula el Factor de Equilibrio (h_izq - h_der)."""
        if not node: return 0
        return self._get_height(node.left) - self._get_height(node.right)

    def _get_min_value_node(self, node):
        """Encuentra el valor mínimo en un subárbol (sucesor)."""
        current = node
        while current.left is not None:
            current = current.left
        return current

    def _right_rotate(self, y):
        """Rotación simple a la Derecha (LL)."""
        x = y.left; T2 = x.right
        x.right = y; y.left = T2
        y.height = 1 + max(self._get_height(y.left), self._get_height(y.right))
        x.height = 1 + max(self._get_height(x.left), self._get_height(x.right))
        return x

    def _left_rotate(self, x):
        """Rotación simple a la Izquierda (RR)."""
        y = x.right; T2 = y.left
        y.left = x; x.right = T2
        x.height = 1 + max(self._get_height(x.left), self._get_height(x.right))
        y.height = 1 + max(self._get_height(y.left), self._get_height(y.right))
        return y
    
    # --- INSERCIÓN (con Balanceo) ---

    def insert(self, root, data):
        """Inserta un nodo y realiza el balanceo si es necesario."""
        
        # 1. Inserción estándar de BST
        if not root: return AVLNode(data)
        elif data < root.data:
            root.left = self.insert(root.left, data)
        else:
            root.right = self.insert(root.right, data)

        # 2. Actualizar altura y balanceo
        root.height = 1 + max(self._get_height(root.left), self._get_height(root.right))
        balance = self._get_balance(root)

        # 3. Rotaciones
        if balance > 1: # Desbalance a la izquierda (LL o LR)
            if data < root.left.data:
                return self._right_rotate(root) # LL
            else:
                root.left = self._left_rotate(root.left) # LR
                return self._right_rotate(root)
        
        if balance < -1: # Desbalance a la derecha (RR o RL)
            if data > root.right.data:
                return self._left_rotate(root) # RR
            else:
                root.right = self._right_rotate(root.right) # RL
                return self._left_rotate(root)

        return root
    
    # --- ELIMINACIÓN (con Balanceo) ---

    def delete(self, root, data):
        """Elimina un nodo y realiza el balanceo si es necesario."""
        
        # 1. Eliminación estándar de BST
        if not root: return root
        if data < root.data:
            root.left = self.delete(root.left, data)
        elif data > root.data:
            root.right = self.delete(root.right, data)
        else: # Nodo encontrado
            if root.left is None: return root.right # 0 o 1 hijo
            elif root.right is None: return root.left # 1 hijo
            temp = self._get_min_value_node(root.right) # 2 hijos
            root.data = temp.data
            root.right = self.delete(root.right, temp.data)
            
        if root is None: return root

        # 2. Actualizar altura y balanceo
        root.height = 1 + max(self._get_height(root.left), self._get_height(root.right))
        balance = self._get_balance(root)
        
        # 3. Rotaciones de rebalanceo (similares a la inserción)
        
        # Caso LL
        if balance > 1 and self._get_balance(root.left) >= 0:
            return self._right_rotate(root)
        # Caso LR
        if balance > 1 and self._get_balance(root.left) < 0:
            root.left = self._left_rotate(root.left)
            return self._right_rotate(root)
        # Caso RR
        if balance < -1 and self._get_balance(root.right) <= 0:
            return self._left_rotate(root)
        # Caso RL
        if balance < -1 and self._get_balance(root.right) > 0:
            root.right = self._right_rotate(root.right)
            return self._left_rotate(root)

        return root
            
    # --- BÚSQUEDA Y RECORRIDOS (DFS & BFS) ---

    def search(self, root, data):
        """Busca un nodo en el AVL."""
        if root is None or root.data == data: return root
        if data < root.data: return self.search(root.left, data)
        return self.search(root.right, data)
    
    def pre_order(self, root):
        if root:
            print(root.data, end=" ")
            self.pre_order(root.left)
            self.pre_order(root.right)

    def in_order(self, root):
        if root:
            self.in_order(root.left)
            print(root.data, end=" ")
            self.in_order(root.right)

    def post_order(self, root):
        if root:
            self.post_order(root.left)
            self.post_order(root.right)
            print(root.data, end=" ")

    def level_order(self, root):
        """Recorrido en Amplitud (BFS), nivel por nivel."""
        if root is None: return
        queue = deque([root])
        output = []
        while queue:
            current_node = queue.popleft()
            output.append(str(current_node.data))
            if current_node.left:
                queue.append(current_node.left)
            if current_node.right:
                queue.append(current_node.right)
        print("Level-order (BFS):", " ".join(output))

    # --- IMPRESIÓN DE GRAFO AVL ---

    def print_tree(self, root):
        """Imprime la estructura del AVL de forma jerárquica."""
        print("\n--- Estructura del AVL (Modo Grafo) ---")
        self._print_tree_recursively(root)
        print("------------------------------------------")

    def _print_tree_recursively(self, node, prefix="", is_left=False):
        """Auxiliar recursivo para imprimir el AVL."""
        if node is not None:
            # Dibuja la rama Derecha (arriba)
            self._print_tree_recursively(node.right, prefix + ("|   " if is_left else "    "), False)
            
            # Dibuja el Nodo actual
            connector = "└── " if is_left else "┌── "
            balance_factor = self._get_balance(node)
            print(prefix + connector + f"{node.data} (H:{node.height} B:{balance_factor})")
            
            # Dibuja la rama Izquierda (abajo)
            self._print_tree_recursively(node.left, prefix + ("    " if is_left else "|   "), True)

# ==============================================================================
# DEMOSTRACIÓN
# ==============================================================================

if __name__ == '__main__':
    print("DEMOSTRACIÓN DEL ÁRBOL AVL COMPLETO 🌳")
    
    avl = AVLTree()
    root = None
    
    # Valores que fuerzan varias rotaciones: [10, 20, 30, 40, 50, 25]
    valores = [50, 25, 75, 10, 35, 60, 90, 5] 
    
    for val in valores:
        root = avl.insert(root, val)
        
    avl.print_tree(root)
    
    print("\n--- Recorridos ---")
    print("Pre-order:", end=" "); avl.pre_order(root); print()
    print("In-order (Ordenado):", end=" "); avl.in_order(root); print()
    print("Post-order:", end=" "); avl.post_order(root); print()
    avl.level_order(root)

    root = avl.delete(root, 75)
    print("\n--- Después de eliminar 75 ---")
    avl.print_tree(root)