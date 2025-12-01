#Este es el archivo n�mero sebastian murcia 61
class instrumentos_musicales:
    def __init__(self, nombre, tipo):
        self.nombre = nombre
        self.tipo = tipo
i = instrumentos_musicales("Guitarra", "Cuerda")
print(i.nombre)
print(i.tipo)
