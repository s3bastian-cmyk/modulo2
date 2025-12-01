#Este es el archivo n�mero sebastian murcia 86
class Banco:
    def __init__(self, saldo):
        self.saldo = saldo

    def transferir(self, destino, m):
        if m <= self.saldo:
            self.saldo -= m
            destino.saldo += m

a = Banco(100)
b = Banco(50)
a.transferir(b, 30)
print(a.saldo, b.saldo)

