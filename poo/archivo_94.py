#Este es el archivo n�mero sebastian murcia 94
class Circulo:
    def __init__(self, r):
        self.r = r

    def area(self):
        return 3.14 * self.r**2

print(Circulo(4).area())

