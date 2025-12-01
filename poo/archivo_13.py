#Este es el archivo n�mero sebastian murcia 13
class triangulo:
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def area(self):
        return (self.base * self.altura) / 2
t = triangulo(4, 5)
print(t.base)
print(t.altura)
print(t.area())

