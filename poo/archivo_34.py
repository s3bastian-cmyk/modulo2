#Este es el archivo n�mero sebastian murcia 34
class calificaciones:
    def __init__(self, materia, nota):
        self.materia = materia
        self.nota = nota
c = calificaciones("matematicas", 95)
print(c.materia)
print(c.nota)

class docentes:
    def __init__(self, nombre, asignatura):
        self.nombre = nombre
        self.asignatura = asignatura
d = docentes("María", "matemáticas")
print(d.nombre)
print(d.asignatura)
