#Este es el archivo n�mero sebastian murcia 57
class universidades:
    def __init__(self, nombre, ubicacion):
        self.nombre = nombre
        self.ubicacion = ubicacion
print("Universidad creada")
u = universidades("Universidad Nacional", "Bogotá")
print(u.nombre)
print(u.ubicacion)