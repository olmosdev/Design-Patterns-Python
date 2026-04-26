class BTreeNode:
    """
    Representa un nodo en un B-Tree.
    't' es el grado mínimo, 'keys' son los datos, 'children' son los hijos.
    """
    def __init__(self, t, leaf=False):
        self.t = t
        self.leaf = leaf
        self.keys = []  
        self.children = [] 
        
    def __str__(self):
        return f"Keys: {self.keys}, Leaf: {self.leaf}"

class BTree:
    def __init__(self, t):
        """Inicializa el B-Tree con el grado mínimo 't'."""
        self.t = t
        self.root = BTreeNode(t, leaf=True)

    # --- Métodos Fundamentales ---

    def search(self, k, node=None):
        """Busca la clave 'k' en el árbol."""
        if node is None:
            node = self.root

        i = 0
        while i < len(node.keys) and k > node.keys[i]:
            i += 1

        if i < len(node.keys) and k == node.keys[i]:
            return (node, i) # Retorna el nodo y el índice de la clave

        if node.leaf:
            return None

        return self.search(k, node.children[i])

    def insert(self, k):
        """Inserta una nueva clave 'k' en el árbol."""
        root = self.root
        
        if len(root.keys) == (2 * self.t - 1):
            s = BTreeNode(self.t, leaf=False)
            s.children.append(root)
            self._split_child(s, 0) # Divide la antigua raíz
            self.root = s
            self._insert_non_full(s, k)
        else:
            self._insert_non_full(root, k)

    def _insert_non_full(self, node, k):
        """Inserta k en un nodo que no está lleno, de forma recursiva."""
        i = len(node.keys) - 1
        
        if node.leaf:
            # Inserta k en la posición correcta en el nodo hoja
            node.keys.append(0)
            while i >= 0 and k < node.keys[i]:
                node.keys[i+1] = node.keys[i]
                i -= 1
            node.keys[i+1] = k
        else:
            # Encuentra el hijo donde debería ir k
            while i >= 0 and k < node.keys[i]:
                i -= 1
            i += 1

            # Si el hijo está lleno, divídelo
            if len(node.children[i].keys) == (2 * self.t - 1):
                self._split_child(node, i)
                
                if k > node.keys[i]:
                    i += 1
            
            self._insert_non_full(node.children[i], k)

    def _split_child(self, parent_node, i):
        """
        Divide el hijo lleno (parent_node.children[i]).
        La clave media sube al padre.
        """
        t = self.t
        full_child = parent_node.children[i]
        new_child = BTreeNode(t, leaf=full_child.leaf)

        # 1. Sube la clave media al padre
        parent_node.keys.insert(i, full_child.keys[t - 1])

        # 2. Divide las claves
        new_child.keys = full_child.keys[t:]
        full_child.keys = full_child.keys[:t - 1]

        # 3. Divide los punteros a hijos (si no es una hoja)
        if not full_child.leaf:
            new_child.children = full_child.children[t:]
            full_child.children = full_child.children[:t]

        # 4. Inserta el nuevo hijo en el padre
        parent_node.children.insert(i + 1, new_child)

    # --- Método de Impresión Adaptado a B-Tree ---

    def print_tree(self):
        """Imprime la estructura del B-Tree de forma jerárquica."""
        print(f"\n--- Estructura del B-Tree (Orden t={self.t}) ---")
        self._print_tree_recursively(self.root)
        print("------------------------------------------")

    def _print_tree_recursively(self, node, prefix="", is_last=True):
        """Auxiliar recursivo para imprimir."""
        if node is None: return

        connector = "└── " if is_last else "├── "
        keys_str = f"[{'|'.join(map(str, node.keys))}]"
        print(prefix + connector + keys_str + (f" (Leaf: {node.leaf})" if node.leaf else ""))

        new_prefix = prefix + ("    " if is_last else "│   ")

        num_children = len(node.children)
        for i, child in enumerate(node.children):
            child_is_last = (i == num_children - 1)
            self._print_tree_recursively(child, new_prefix, child_is_last)

# ==============================================================================
# DEMOSTRACIÓN Y CASOS DE USO
# ==============================================================================

if __name__ == '__main__':
    
    # ----------------------------------------------------
    # Caso de Uso 1: Inserciones que fuerzan división de la raíz
    # ----------------------------------------------------
    print("=== CASO 1: CREACIÓN CON DIVISIÓN DE RAÍZ (t=3) ===")
    
    b_tree1 = BTree(t=3)
    # Máximo de claves = 5 (2*3 - 1)
    claves_c1 = [10, 20, 30, 40, 50, 60, 70] 
    
    for k in claves_c1:
        print(f"-> Insertando {k}...")
        b_tree1.insert(k)
    
    # Después de insertar 60 (clave media: 30), el árbol debería tener altura 2.
    b_tree1.print_tree()

    # ----------------------------------------------------
    # Caso de Uso 2: División interna y búsqueda
    # ----------------------------------------------------
    print("\n=== CASO 2: INSERCIÓN CON DIVISIÓN INTERNA ===")

    # Ahora insertamos claves que van a diferentes hijos:
    claves_c2 = [15, 25, 35] 
    for k in claves_c2:
        print(f"-> Insertando {k}...")
        b_tree1.insert(k)

    b_tree1.print_tree() 
    # Notar cómo 25 fuerza la división de un nodo hijo.

    # ----------------------------------------------------
    # Caso de Uso 3: Búsquedas Específicas
    # ----------------------------------------------------
    print("\n=== CASO 3: PRUEBAS DE BÚSQUEDA ===")
    
    buscar = [10, 55, 70, 5]
    for k in buscar:
        resultado = b_tree1.search(k)
        if resultado:
            node, index = resultado
            print(f"Buscando {k}: ENCONTRADO en nodo: [{node.keys}]")
        else:
            print(f"Buscando {k}: NO ENCONTRADO.")
            
    # ----------------------------------------------------
    # Caso de Uso 4: Árbol con mayor orden (t=2)
    # ----------------------------------------------------
    print("\n=== CASO 4: ÁRBOL B MÁS PEQUEÑO (t=2) ===")
    
    b_tree2 = BTree(t=2)
    # Máximo de claves = 3 (2*2 - 1)
    claves_c4 = [1, 2, 3, 4, 5, 6, 7]
    
    for k in claves_c4:
        b_tree2.insert(k)
        
    b_tree2.print_tree()