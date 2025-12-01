#Este es el archivo n�mero sebastian murcia 98
class Cola:
    def __init__(self):
        self.items = []

    def push(self, x):
        self.items.append(x)

    def pop(self):
        return self.items.pop(0)

c = Cola()
c.push(1)
c.push(2)
print(c.pop())

