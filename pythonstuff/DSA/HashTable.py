class HashTable:
    def __init__(self, size=10):
        self.size = size
        self.table = [[] for _ in range(size)]  # Lista de "cubetas" (buckets)

    # Función hash personalizada (determinística)
    def _hash(self, key):
        total = 0
        for char in key:
            total += ord(char)   # Convierte cada letra en su valor ASCII
        return total % self.size

    # Insertar o actualizar
    def insert(self, key, value):
        index = self._hash(key)
        for pair in self.table[index]:
            if pair[0] == key:
                pair[1] = value  # Actualiza el valor si la clave ya existe
                return
        self.table[index].append([key, value])  # Agrega nuevo par

    # Obtener
    def get(self, key):
        index = self._hash(key)
        for pair in self.table[index]:
            if pair[0] == key:
                return pair[1]
        return None  # Clave no encontrada

    # Eliminar
    def delete(self, key):
        index = self._hash(key)
        for i, pair in enumerate(self.table[index]):
            if pair[0] == key:
                del self.table[index][i]
                return True
        return False

    # Imprimir toda la tabla
    def print_table(self):
        print("Contenido de la tabla hash:")
        for i, bucket in enumerate(self.table):
            print(f"Índice {i}: {bucket}")

# Crear la tabla hash
tabla = HashTable(size=7)

# Insertar elementos
tabla.insert("nombre", "Carlos")
tabla.insert("edad", 30)
tabla.insert("profesion", "Ingeniero")
tabla.insert("pais", "México")
tabla.insert("ciudad", "Guadalajara")

# Mostrar tabla
tabla.print_table()

# Obtener valores
print("\nObtener algunos valores:")
print("nombre →", tabla.get("nombre"))
print("pais →", tabla.get("pais"))
print("ciudad →", tabla.get("ciudad"))

# Actualizar un valor
tabla.insert("edad", 31)
print("\nDespués de actualizar 'edad':")
tabla.print_table()

# Eliminar una clave
tabla.delete("profesion")
print("\nDespués de eliminar 'profesion':")
tabla.print_table()

tabla.insert("fraccionamiento", "Chulavista")
tabla.print_table()
