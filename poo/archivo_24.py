#Este es el archivo n�mero sebastian murcia 24
class Direccion:
    def __init__(self, ciudad, calle):
        self.ciudad = ciudad
        self.calle = calle

print(Direccion("Bogotá", "Calle 10").ciudad)
print(Direccion("Bogotá", "Calle 10").calle)
d = Direccion("Bogotá", "Calle 10")
print(d.ciudad)
