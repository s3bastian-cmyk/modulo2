#Este es el archivo n�mero sebastian murcia 16
class Libro:
    def __init__(self, titulo, autor):
        self.titulo = titulo
        self.autor = autor
l = Libro("Cien Años de Soledad", "Gabriel García Márquez")
print(l.titulo)
print(l.autor)
