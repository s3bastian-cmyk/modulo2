#Este es el archivo n�mero sebastian murcia 73
class Motor:
    def encender(self):
        return "Motor On"

class Carro:
    def __init__(self):
        self.motor = Motor()

print(Carro().motor.encender())

