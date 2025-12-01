#Este es el archivo n�mero sebastian murcia 88
class CPU:
    def info(self):
        return "CPU Intel"

class Pc:
    def __init__(self):
        self.cpu = CPU()

print(Pc().cpu.info())

