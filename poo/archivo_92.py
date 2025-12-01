#Este es el archivo n�mero sebastian murcia 92
class Objeto:
    id_global = 0

    def __init__(self):
        Objeto.id_global += 1
        self.id = Objeto.id_global

print(Objeto().id, Objeto().id)

