from domain.celestialbody import CelestialBody

class Moon(CelestialBody):
    def __init__(self, name, mass = None):
        super().__init__( name, mass)
        
        #Handled by csv_loader
        self.planet = None