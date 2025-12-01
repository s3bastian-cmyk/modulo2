#Este es el archivo n�mero sebastian murcia 97
class Config:
    def __init__(self, **kwargs):
        self.data = kwargs

c = Config(host="localhost", port=8080)
print(c.data)

