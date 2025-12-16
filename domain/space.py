class Space:
    def __init__(self, stars, planets, moons) -> None:
        self._stars = stars
        self._planets = planets
        self._moons = moons

        self._by_name = {
            body.name.lower(): body
            for body in (*stars, *planets, *moons)
        }
    
    def get(self, name: str):
        if not name:
            return None
        return self._by_name.get(name.lower())
    
    def all_planets(self):
        return list(self._planets)
    
    def all_stars(self):
        return list(self._stars)
    
    def all_moons(self):
        return list(self._moons)