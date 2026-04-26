# Definición del nodo
class Node:
    def __init__(self, data):
        self.data = data      # Dato almacenado
        self.next = None      # Referencia al siguiente nodo


# Definición de la lista ligada simple
class LinkedList:
    def __init__(self):
        self.head = None      # Puntero al primer nodo

    # Insertar al final
    def append(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    # Insertar al inicio
    def prepend(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    # Eliminar un nodo por valor
    def delete(self, data):
        if not self.head:
            print("La lista está vacía.")
            return

        # Si el nodo a eliminar es el primero
        if self.head.data == data:
            self.head = self.head.next
            return

        # Buscar el nodo a eliminar
        current = self.head
        while current.next and current.next.data != data:
            current = current.next

        # Si no se encontró el dato
        if not current.next:
            print(f"Elemento '{data}' no encontrado.")
            return

        # Eliminar el nodo
        current.next = current.next.next

    # Buscar un valor
    def search(self, data):
        current = self.head
        while current:
            if current.data == data:
                return True
            current = current.next
        return False

    # Imprimir la lista
    def printList(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")

    # Obtener la longitud de la lista
    def length(self):
        count = 0
        current = self.head
        while current:
            count += 1
            current = current.next
        return count

# Crear una lista ligada
my_list = LinkedList()

# Insertar elementos
my_list.append("A")
my_list.append("B")
my_list.append("C")

print("Lista inicial:")
my_list.printList()

# Insertar al inicio
my_list.prepend("Inicio")
print("\nDespués de prepend:")
my_list.printList()

# Eliminar un elemento
my_list.delete("B")
print("\nDespués de eliminar 'B':")
my_list.printList()

# Buscar un elemento
print("\n¿Existe 'C' en la lista?:", my_list.search("C"))
print("¿Existe 'Z' en la lista?:", my_list.search("Z"))

# Longitud de la lista
print("\nLongitud de la lista:", my_list.length())
