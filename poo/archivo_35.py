#Este es el archivo n�mero sebastian murcia 35
class enchufes:
    def __init__(self, tipo, voltaje):
        self.tipo = tipo
        self.voltaje = voltaje
e = enchufes("Tipo C", 220)
print(e.tipo)
print(e.voltaje)

class cables:
    def __init__(self, tipo, longitud):
        self.tipo = tipo
        self.longitud = longitud
c = cables("Tipo c", "2 metros")
print(c.tipo)
print(c.longitud)
