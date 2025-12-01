#Este es el archivo n�mero sebastian murcia 65
class Animal:
    def sonido(self):
        return "?"

class Perro(Animal):
    def sonido(self):
        return "Guau"

print(Perro().sonido())

