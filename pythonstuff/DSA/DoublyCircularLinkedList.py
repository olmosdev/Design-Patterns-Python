# Nodo de una lista doblemente circular
class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None     # Nodo anterior
        self.next = None     # Nodo siguiente


# Clase de la lista doblemente circular
class DoublyCircularLinkedList:
    def __init__(self):
        self.head = None     # Nodo inicial

    # Insertar al final
    def append(self, data):
        new_node = Node(data)
        if not self.head:  # Lista vacía
            self.head = new_node
            self.head.next = self.head
            self.head.prev = self.head
            return

        last = self.head.prev   # Último nodo
        last.next = new_node
        new_node.prev = last
        new_node.next = self.head
        self.head.prev = new_node

    # Insertar al inicio
    def prepend(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            self.head.next = self.head
            self.head.prev = self.head
            return

        last = self.head.prev
        new_node.next = self.head
        new_node.prev = last
        last.next = new_node
        self.head.prev = new_node
        self.head = new_node

    # Eliminar un nodo por valor
    def delete(self, data):
        if not self.head:
            print("La lista está vacía.")
            return

        current = self.head

        # Buscar el nodo a eliminar
        while True:
            if current.data == data:
                break
            current = current.next
            if current == self.head:
                print(f"Elemento '{data}' no encontrado.")
                return

        # Caso: único nodo
        if current.next == self.head and current.prev == self.head:
            self.head = None
            return

        # Caso: eliminar head
        if current == self.head:
            last = self.head.prev
            self.head = self.head.next
            self.head.prev = last
            last.next = self.head
            return

        # Caso general
        current.prev.next = current.next
        current.next.prev = current.prev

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

    # Imprimir hacia adelante
    def print_forward(self):
        if not self.head:
            print("Lista vacía.")
            return
        current = self.head
        while True:
            print(current.data, end=" <-> ")
            current = current.next
            if current == self.head:
                break
        print("(vuelve al inicio)")

    # Imprimir hacia atrás
    def print_backward(self):
        if not self.head:
            print("Lista vacía.")
            return
        current = self.head.prev  # Empezar desde el último
        while True:
            print(current.data, end=" <-> ")
            current = current.prev
            if current == self.head.prev:
                break
        print("(vuelve al final)")

    # Contar elementos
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

# Crear una lista doblemente circular
dcll = DoublyCircularLinkedList()

# Insertar elementos
dcll.append("A")
dcll.append("B")
dcll.append("C")

print("Lista hacia adelante:")
dcll.print_forward()

# Insertar al inicio
dcll.prepend("Inicio")
print("\nDespués de prepend:")
dcll.print_forward()

# Eliminar un elemento
dcll.delete("B")
print("\nDespués de eliminar 'B':")
dcll.print_forward()

# Imprimir hacia atrás
print("\nLista en orden inverso:")
dcll.print_backward()

# Buscar elementos
print("\n¿Existe 'C'?:", dcll.search("C"))
print("¿Existe 'Z'?:", dcll.search("Z"))

# Longitud de la lista
print("\nLongitud de la lista:", dcll.length())
