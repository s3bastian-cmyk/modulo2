#Este es el archivo n�mero sebastian murcia 75
class Empleado:
    def __init__(self, n):
        self.n = n

class Empresa:
    def __init__(self):
        self.emps = []

    def agregar(self, e):
        self.emps.append(e)

emp = Empresa()
emp.agregar(Empleado("Sebas"))
print(emp.emps[0].n)

