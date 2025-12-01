#Este es el archivo n�mero sebastian murcia 64
class Producto:
    def __init__(self, precio):
        self._precio = precio

    @property
    def precio(self):
        return self._precio

    @precio.setter
    def precio(self, p):
        if p > 0:
            self._precio = p

p = Producto(50)
p.precio = 70
print(p.precio)

