#Este es el archivo n�mero sebastian murcia 66
class A:
    def hola(self):
        return "Hola"

class B:
    def adios(self):
        return "Adiós"

class C(A, B):
        pass

print(C().hola(), C().adios())

