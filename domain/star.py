from domain.celestialbody import CelestialBody

class Star(CelestialBody):
    def __init__(self, name, mass = None):
        super().__init__(name, mass)
        
        # Handled by csv_loader
        self.planets = []