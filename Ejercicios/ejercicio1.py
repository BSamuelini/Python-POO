class Jugador:
    #Constructor
    def __init__(self, dor, nom, eq):
        self.dorsal = dor
        self.nombre = nom
        self.equipo = eq

    def mostrar(self):
        print(f"{self.dorsal}.{self.nombre} : {self.equipo}")

class Equipo:
    def __init__(self, nom_eq):
        self.nombre_equipo = nom_eq

#Programa principal
equipo1 = Equipo("Mallami FC")
equipo2 = Equipo("Real Betis")
equipo3 = Equipo("Real Vardrid")

jugador1 = Jugador(10, "Messi", 1)
jugador2 = Jugador(8, "Pablo Fornals", 2)
jugador3 = Jugador(7, "Fictisius Jr.", 3)

jugador1.mostrar()
jugador2.mostrar()
jugador3.mostrar()