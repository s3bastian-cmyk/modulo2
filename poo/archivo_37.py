#Este es el archivo n�mero sebastian murcia 37
class tierra_caliente:
    def __init__(self, ubicacion, temperatura):
        self.ubicacion = ubicacion
        self.temperatura = temperatura
t = tierra_caliente("Desierto", 45)
print(t.ubicacion)
print(t.temperatura)
