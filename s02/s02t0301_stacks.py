# Importar el elemento NODO
from s02t0108_node import Node


class Stack:
    # Constructor
    def __init__(self):
        self.top = None
        self.size = 0

    # Verifica si está vacía
    def is_empty(self):
        return self.top is None

    # Método push
    def push(self, data):
        new_node = Node(data)
        new_node.next = self.top
        self.top = new_node
        self.size += 1

    # Método pop
    def pop(self):
        # Si está vacía la pila
        if self.is_empty():
            return None
        # Tomo referencia del top
        popped_value = self.top.data
        self.top = self.top.next
        self.size -= 1
        return popped_value

    # La operación peek permite inspeccionar el top sin retirarlo
    def peek(self):
        if self.is_empty():
            return None
        return self.top.data

    # Borrado de pila
    def clear(self):
        self.top = None
        self.size = 0

    # Retorna el tamaño de la pila
    def get_size(self):
        return self.size

    # Imprime el stack
    def print_stack(self):
        current = self.top
        stack_values = []
        while current:
            stack_values.append(current.data)
            current = current.next
        print(stack_values)


# Función principal
def main():
    # Creo el stack
    book_stack = Stack()

    # Agregar libros con push (LIFO: el último en entrar es el primero en salir)
    book_stack.push("Investor Coach")
    book_stack.push("Vivir de las fibras")
    book_stack.push("Pequeño cerdo capitalista")
    book_stack.push("Money coach")
    book_stack.push("Padre rico padre pobre")

    # Orden para leer los libros
    print("Para volverte un maestro")
    print("de las finanzas personales")
    print("debes leer los libros en el siguiente orden:")
    while not book_stack.is_empty():
        print(book_stack.pop())


if __name__ == "__main__":
    main()