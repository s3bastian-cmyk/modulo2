#Este es el archivo n�mero sebastian murcia 82
class Inventario:
    def __init__(self):
        self.items = {}

    def agregar(self, n, c):
        self.items[n] = c

inv = Inventario()
inv.agregar("Mouse", 10)
print(inv.items)

