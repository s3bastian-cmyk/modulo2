#Este es el archivo n�mero sebastian murcia 53
class champions_league:
    def __init__(self, equipo, goles):
        self.equipo = equipo
        self.goles = goles
c = champions_league("Real Madrid", 27)
c = champions_league("AC Milan", 7) 
print(c.equipo)
print(c.goles)

