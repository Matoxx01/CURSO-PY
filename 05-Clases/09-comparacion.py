import os

os.system('cls')

class Coordenadas:
    def __init__(self, lat, lon):
        self.lat = lat
        self.lon = lon

    # Python infiere que si la funcion de __eq__ (equal) es x
    # debe ser lo mismo (pero al contrario) en __ne__ (not equal)
    # esto quiere decir que solo basta con poner el __eq__
    # es lo mismo para __lt__ y __le__

    # Es para que en la comparativa == sea por los parametros 
    # 'lan' y 'lon' en vez de por el espacio en la memoria RAM
    # como sale en 'print(coords, coords2)'
    def __eq__(self, otro):
        return self.lat == otro.lat and self.lon == otro.lon

    # Es para que en la comparativa != sea por los parametros 
    # 'lan' y 'lon' en vez de por el espacio en la memoria RAM
    # como sale en 'print(coords, coords2)'
    def __ne__(self, otro):
        return self.lat != otro.lat or self.lon != otro.lon
    
    # Es para que en la comparativa < sea por los parametros 
    # 'lan' y 'lon' en vez de por el espacio en la memoria RAM
    # como sale en 'print(coords, coords2)'
    def __lt__(self, otro):
        return self.lat + self.lon < otro.lat + otro.lon
    
    # Es para que en la comparativa <= sea por los parametros 
    # 'lan' y 'lon' en vez de por el espacio en la memoria RAM
    # como sale en 'print(coords, coords2)'
    def __le__(self, otro):
        return self.lat + self.lon <= otro.lat + otro.lon


coords = Coordenadas(45, 27)
coords2 = Coordenadas(45, 27)

print(coords, coords2)

print(coords != coords2)

print(coords < coords2)

print(coords <=  coords2)