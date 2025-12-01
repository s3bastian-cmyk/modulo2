#Este es el archivo n�mero sebastian murcia 63
class Cuenta:
    def __init__(self, saldo):
        self.__saldo = saldo

    def ver(self):
        return self.__saldo

c = Cuenta(200)
print(c.ver())

