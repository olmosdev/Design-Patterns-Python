# Nodo de una lista doblemente ligada
class Node:
    def __init__(self, data):
        self.data = data        # Dato almacenado
        self.prev = None        # Puntero al nodo anterior
        self.next = None        # Puntero al nodo siguiente


# Clase de la lista doblemente ligada
class DoublyLinkedList:
    def __init__(self):
        self.head = None        # Puntero al primer nodo

    # Insertar al final
    def append(self, data):
        new_node = Node(data)
        if not self.head:       # Si la lista está vacía
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node
        new_node.prev = current

    # Insertar al inicio
    def prepend(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        new_node.next = self.head
        self.head.prev = new_node
        self.head = new_node

    # Eliminar un nodo por valor
    def delete(self, data):
        if not self.head:
            print("La lista está vacía.")
            return

        current = self.head

        # Si el nodo a eliminar es el primero
        if current.data == data:
            if current.next:
                current.next.prev = None
            self.head = current.next
            return

        # Buscar el nodo a eliminar
        while current and current.data != data:
            current = current.next

        if not current:
            print(f"Elemento '{data}' no encontrado.")
            return

        # Actualizar enlaces
        if current.next:
            current.next.prev = current.prev
        if current.prev:
            current.prev.next = current.next

    # Buscar un valor
    def search(self, data):
        current = self.head
        while current:
            if current.data == data:
                return True
            current = current.next
        return False

    # Imprimir la lista hacia adelante
    def print_forward(self):
        current = self.head
        while current:
            print(current.data, end=" <-> ")
            current = current.next
        print("None")

    # Imprimir la lista hacia atrás
    def print_backward(self):
        if not self.head:
            print("None")
            return
        current = self.head
        while current.next:     # Ir al último nodo
            current = current.next
        while current:
            print(current.data, end=" <-> ")
            current = current.prev
        print("None")

    # Obtener longitud de la lista
    def length(self):
        count = 0
        current = self.head
        while current:
            count += 1
            current = current.next
        return count

# Crear una lista doblemente ligada
dll = DoublyLinkedList()

# Insertar elementos
dll.append("A")
dll.append("B")
dll.append("C")

print("Lista hacia adelante:")
dll.print_forward()

# Insertar al inicio
dll.prepend("Inicio")
print("\nDespués de prepend:")
dll.print_forward()

# Eliminar un elemento
dll.delete("B")
print("\nDespués de eliminar 'B':")
dll.print_forward()

# Imprimir hacia atrás
print("\nLista en orden inverso:")
dll.print_backward()

# Buscar elementos
print("\n¿Existe 'C'?:", dll.search("C"))
print("¿Existe 'Z'?:", dll.search("Z"))

# Tamaño de la lista
print("\nLongitud de la lista:", dll.length())
