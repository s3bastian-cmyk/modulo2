#Este es el archivo n�mero sebastian murcia 77
class Pedido:
    def __init__(self):
        self.items = []

    def add(self, item):
        self.items.append(item)

p = Pedido()
p.add("Pizza")
print(p.items)

