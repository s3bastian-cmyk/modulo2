#Este es el archivo n�mero sebastian murcia 10
class numero_par:
    def __init__(self, valor):
        self.valor = valor
n = numero_par(4)
print(n.valor) 
if n.valor % 2 == 0:
    print("El n�mero es par")   
else:
    print("El n�mero es impar")
     

