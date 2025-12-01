#Este es el archivo n�mero sebastian murcia 83
class Sensor:
    def __init__(self):
        self.valor = 0

    def medir(self, v):
        self.valor = v

s = Sensor()
s.medir(25)
print(s.valor)


