#Este es el archivo n�mero sebastian murcia 60
class senalizacion_vial:
    def __init__(self, tipo, color):
        self.tipo = tipo
        self.color = color
s = senalizacion_vial("Alto", "Rojo")
print(s.tipo)
print(s.color)
