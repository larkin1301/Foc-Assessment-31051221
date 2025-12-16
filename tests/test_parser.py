from query import query_parser


def test_PR_01_detect_planet_and_moons():
    # PR-01: Detect planet + moons
    parsed = query_parser.parse("how many moons does earth have")
    assert parsed["planet"] == "earth"
    assert parsed["attribute"] == "moons"


def test_PR_02_detect_planet_and_mass():
    # PR-02: Detect planet + mass
    parsed = query_parser.parse("how massive is neptune")
    assert parsed["planet"] == "neptune"
    assert parsed["attribute"] == "mass"


def test_PR_03_detect_planet_and_distance():
    # PR-03: Detect planet + distance
    parsed = query_parser.parse("distance mars")
    assert parsed["planet"] == "mars"
    assert parsed["attribute"] == "distance"


def test_PR_04_no_planet_detected():
    # PR-04: Unknown/no planet in input
    parsed = query_parser.parse("how many moons are there")
    assert parsed["planet"] is None


def test_PR_05_handles_punctuation():
    # PR-05: Handles punctuation
    parsed = query_parser.parse("How many moons does Earth have?")
    assert parsed["planet"] == "earth"
    assert parsed["attribute"] == "moons"
