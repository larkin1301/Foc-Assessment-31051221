import pandas as pd

from domain.space import Space
from domain.star import Star
from domain.planet import Planet
from domain.moon import Moon


def load_space_from_csv(path: str) -> Space:
    df = pd.read_csv(path)

    stars = {}
    planets = {}
    moons = []

    # Stars
    for _, row in df[df["type"] == "star"].iterrows():
        star = Star(
            name = row["name"],
            mass = row["mass"]
        )
        stars[star.name] = star

    # Planets
    for _, row in df[df["type"] == "planet"].iterrows():
        planet = Planet(
            name = row["name"],
            mass = row["mass"],
            distance = row["distance"]
        )

        planet.star = stars[row["orbits"]]
        planets[planet.name] = planet
        star.planets.append(planet)

    # Moons
    for _, row in df[df["type"] == "moon"].iterrows():
        moon = Moon(
            name = row["name"],
            mass = row["mass"],
        )

        planet = planets[row["orbits"]]
        planet.moons.append(moon)
        moons.append(moon)
    
    return Space(
        stars = list(stars.values()),
        planets = list(planets.values()),
        moons = moons
    )