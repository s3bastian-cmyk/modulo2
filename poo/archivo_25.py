#Este es el archivo n�mero sebastian murcia 25
class Banco:
    def __init__(self, saldo):
        self.saldo = saldo

    def depositar(self, m):
        self.saldo += m

b = Banco(100)
b.depositar(50)
print(b.saldo)
print(Banco(200).saldo)
d = Banco(300)
print(d.saldo)
print(d.saldo + 100)
print(d.saldo)
print(Banco(400).saldo)
print(Banco(500).saldo + 200)
print(Banco(600).saldo)
print(b.saldo)
print(b.saldo + 150)    
print(b.saldo)
print(Banco(700).saldo)
print(d.saldo)
d.depositar(200)    
print(d.saldo)
print(Banco(800).saldo)
print(Banco(900).saldo + 300)
print(Banco(1000).saldo)
print(b.saldo)
b.depositar(100)
