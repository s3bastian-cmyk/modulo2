#Este es el archivo n�mero sebastian murcia 99
class Pila:
    def __init__(self):
        self.pila = []

    def push(self, x):
        self.pila.append(x)

    def pop(self):
        return self.pila.pop()

p = Pila()
p.push(3)
print(p.pop())

