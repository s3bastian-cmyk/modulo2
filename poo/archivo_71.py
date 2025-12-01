#Este es el archivo n�mero sebastian murcia 71
class Persona:
    def __init__(self, n):
        self.n = n

    def __str__(self):
        return f"Persona: {self.n}"

print(Persona("Sebastián"))
