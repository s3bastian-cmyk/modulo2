#Este es el archivo n�mero sebastian murcia 70
class Punto:
    def __init__(self, x):
        self.x = x

    def __add__(self, otro):
        return Punto(self.x + otro.x)

print((Punto(2) + Punto(3)).x)

