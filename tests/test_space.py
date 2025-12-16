from domain.space import Space
from domain.planet import Planet


def test_DL_03_lookup_known_planet():
    # DL-03: Lookup known planet
    planets = [Planet("Earth", 5.97, 1.0)]
    space = Space(stars=[], planets=planets, moons=[])

    earth = space.get("earth")
    assert earth is not None
    assert earth.name == "Earth"


def test_DL_04_lookup_is_case_insensitive():
    # DL-04: Lookup is case-insensitive
    planets = [Planet("Earth", 5.97, 1.0)]
    space = Space(stars=[], planets=planets, moons=[])

    earth = space.get("EaRtH")
    assert earth is not None
    assert earth.name == "Earth"


def test_space_all_planets_returns_list():
    planets = [Planet("Mars", 0.642, 1.52)]
    space = Space(stars=[], planets=planets, moons=[])
    result = space.all_planets()

    assert isinstance(result, list)
    assert len(result) == 1
    assert result[0].name == "Mars"
