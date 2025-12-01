#Este es el archivo n�mero sebastian murcia 8
class Computadora:
    def __init__(self, marca, procesador):
        self.marca = marca
        self.procesador = procesador
comp = Computadora("Dell", "Intel i7")
print(comp.marca)
print(comp.procesador)
