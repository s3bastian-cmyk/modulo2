#Este es el archivo n�mero sebastian murcia 9
class Circulo:
    def __init__(self, r):
        self.r = r

    def area(self):
        return 3.1416 * self.r**2

print(Circulo(5).area())
c = Circulo(5)
print(c.r)
print(c.area())

