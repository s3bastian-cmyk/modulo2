#Este es el archivo n�mero sebastian murcia 11
class cuadrado:
    def __init__(self, lado):
        self.lado = lado

    def area(self):
        return self.lado * self.lado
c = cuadrado(4)
print(c.lado)
print(c.area())

