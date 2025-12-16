from domain.celestialbody import CelestialBody

class Planet(CelestialBody):
    def __init__(self, name, mass = None, distance = None):
        super().__init__(name, mass)
        self.distance = distance

        # Handled by csv_loader
        self.star = None
        self.moons = []
    
    def count_moons(self):
        return len(self.moons)
