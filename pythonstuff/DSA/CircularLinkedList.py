# Nodo de la lista circular
class Node:
    def __init__(self, data):
        self.data = data       # Valor del nodo
        self.next = None       # Referencia al siguiente nodo


# Clase de la lista circular
class CircularLinkedList:
    def __init__(self):
        self.head = None       # Nodo inicial

    # Insertar al final
    def append(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            self.head.next = self.head   # Apunta a sí misma
            return
        current = self.head
        while current.next != self.head:
            current = current.next
        current.next = new_node
        new_node.next = self.head

    # Insertar al inicio
    def prepend(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            self.head.next = self.head
            return
        current = self.head
        while current.next != self.head:
            current = current.next
        current.next = new_node
        new_node.next = self.head
        self.head = new_node

    # Eliminar un nodo por valor
    def delete(self, data):
        if not self.head:
            print("La lista está vacía.")
            return

        current = self.head
        prev = None

        # Caso especial: eliminar el único nodo
        if current.data == data and current.next == self.head:
            self.head = None
            return

        # Buscar el nodo a eliminar
        while True:
            if current.data == data:
                break
            prev = current
            current = current.next
            if current == self.head:
                print(f"Elemento '{data}' no encontrado.")
                return

        # Eliminar el nodo encontrado
        if current == self.head:
            # Eliminar el nodo head
            temp = self.head
            while temp.next != self.head:
                temp = temp.next
            temp.next = self.head.next
            self.head = self.head.next
        else:
            prev.next = current.next

    # Buscar un valor
    def search(self, data):
        if not self.head:
            return False
        current = self.head
        while True:
            if current.data == data:
                return True
            current = current.next
            if current == self.head:
                break
        return False

    # Imprimir la lista
    def printList(self):
        if not self.head:
            print("Lista vacía.")
            return
        current = self.head
        while True:
            print(current.data, end=" -> ")
            current = current.next
            if current == self.head:
                break
        print("(regresa al inicio)")

    # Obtener la longitud de la lista
    def length(self):
        if not self.head:
            return 0
        count = 0
        current = self.head
        while True:
            count += 1
            current = current.next
            if current == self.head:
                break
        return count

# Crear una lista circular
cll = CircularLinkedList()

# Insertar elementos
cll.append("A")
cll.append("B")
cll.append("C")

print("Lista circular:")
cll.printList()

# Insertar al inicio
cll.prepend("Inicio")
print("\nDespués de prepend:")
cll.printList()

# Eliminar un elemento
cll.delete("B")
print("\nDespués de eliminar 'B':")
cll.printList()

# Buscar elementos
print("\n¿Existe 'C'?:", cll.search("C"))
print("¿Existe 'Z'?:", cll.search("Z"))

# Longitud
print("\nLongitud de la lista:", cll.length())
