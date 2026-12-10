# Creando la clase Nodo
class Node:
    # Constructor
    def __init__(self, data=None):
        self.data = data
        self.next = None

    def iter(self):
        current = self
        while current is not None:
            yield current.data
            current = current.next


# Testear nuestra clase nodo
node_01 = Node("eggs")
node_02 = Node("ham")
node_03 = Node("bacon")

# Enlazando los nodos
node_01.next = node_02
node_02.next = node_03

# Recorrido de la lista
for val in node_01.iter():
    print(val)