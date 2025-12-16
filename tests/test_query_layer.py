def test_QL_01_empty_input(ql):
    # QL-01: Empty input
    out = ql.handle("")
    assert isinstance(out, str)
    assert "specify" in out.lower() or "enter" in out.lower()


def test_QL_02_unknown_planet_or_no_planet(ql):
    # QL-02: Unknown planet / no planet detected
    out = ql.handle("tell me about something")
    assert isinstance(out, str)
    assert "specify a planet" in out.lower() or "planet" in out.lower()


def test_QL_03_moons_query(ql):
    # QL-03: Moons query
    out = ql.handle("how many moons does earth have")
    assert "earth" in out.lower()
    assert any(ch.isdigit() for ch in out)


def test_QL_04_mass_query(ql):
    # QL-04: Mass query
    out = ql.handle("how massive is neptune")
    assert "neptune" in out.lower()
    assert "10^24" in out.lower() or "10^24" in out or "10^24" in out.replace(" ", "")


def test_QL_05_distance_query(ql):
    # QL-05: Distance query
    out = ql.handle("distance mars")
    assert "mars" in out.lower()
    assert "au" in out.lower()


def test_QL_06_default_everything(ql):
    # QL-06: Default "everything" output
    out = ql.handle("saturn")
    low = out.lower()
    assert "saturn" in low
    assert "mass" in low
    assert "distance" in low
    assert "moon" in low


def test_QL_07_pluto_behaviour_matches_design(ql):
    # QL-07: Planet not in data / discrepancy behaviour
    out = ql.handle("how massive is pluto")
    low = out.lower()
    assert ("specify a planet" in low) or ("unable to find" in low) or ("pluto" in low)
