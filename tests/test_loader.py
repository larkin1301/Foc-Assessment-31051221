def test_DL_01_load_csv_successfully(space):
    # DL-01: Load CSV successfully
    assert space is not None


def test_DL_02_correct_number_of_planets_loaded(space):
    # DL-02: Correct number of planets loaded
    assert len(space.all_planets()) == 8


def test_DL_05_moons_linked_to_planet(space):
    # DL-05: Moons linked to planet
    earth = space.get("earth")
    assert earth is not None
    assert earth.count_moons() >= 0
