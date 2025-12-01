#Este es el archivo n�mero sebastian murcia 69
class Usuario:
    total = 0
    def __init__(self):
        Usuario.total += 1

    @classmethod
    def contar(cls):
        return cls.total

Usuario(); Usuario()
print(Usuario.contar())

