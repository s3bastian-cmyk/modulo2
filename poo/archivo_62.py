#Este es el archivo n�mero sebastian murcia 62
class dispositivos_electronicos:
    def __init__(self, tipo, marca):
        self.tipo = tipo
        self.marca = marca
d = dispositivos_electronicos("Teléfono", "Apple")
print(d.tipo)
print(d.marca)

