# Introduction

This test plan seeks to verify the following:
- Data is loaded correctly by infrastructure, csv_loader.py, into appropriate objects, /domain/
- User queries are answered with suitable information regarding planet, and attribute where applicable
- User input is validated and unknown requests are handled safely
- Both interfaces are tested for basic functionality

# Scope
- CSV is loaded into /domain/ classes; Space, CelestialBody, Star, Planet, Moon.
- Class functions, Space.get() - lookup and listing planets & Planet.count_moons() - counts quantity of planets moons.
- Query parsing, query_parser.parse()
- Query answering, QueryLayer.handle()
- CLI & GUI interaction via manual tests

## Not included
- Data source verification, solar system data is from wikipedia but the sources were not verified.
- Performance testing, the dataset is small.
- Other bodies within the solar system which are not planets (Sorry, Pluto :( )

# Assumptions
- Data file exists at "sampledata/planets.csv"
- CSV contains all solar system data, including stars, planets and moons (with listed orbits).
- Queries will include keywords: 
KEYWORDS = {
    "moons" : ["moon", "moons"],
    "mass" : ["mass", "heavy"],
    "distance" : ["distance", "far", "from the sun"] 
} 
or 'everything' which is handled as default.

# Tests

## Data Loading
| ID | Test | Steps / Input | Expected Result | Status |
|----|------|---------------|-----------------|--------|
| DL-01 | Load CSV successfully | Run program with valid CSV path | Program starts without crashing | Pass |
| DL-02 | Correct number of planets loaded | Call `len(space.all_planets())` | Matches number of planets in CSV | Pass |
| DL-03 | Lookup known planet | `space.get("earth")` | Returns Planet object named "Earth" | Pass |
| DL-04 | Case-insensitive lookup | `space.get("EaRtH")` | Returns same Planet object | Pass |
| DL-05 | Moons linked to planet | `planet.count_moons()` for Earth | Returns expected number | Pass |

## Query Parser
| ID | Test | Input | Expected Result | Status |
|----|------|-------|-----------------|--------|
| PR-01 | Detect planet + moons | `how many moons does earth have` | planet=`earth`, attribute=`moons` | Pass |
| PR-02 | Detect planet + mass | `how massive is neptune` | planet=`neptune`, attribute=`mass` | Pass |
| PR-03 | Detect planet + distance | `distance mars` | planet=`mars`, attribute=`distance` | Pass |
| PR-04 | No planet detected | `how many moons are there` | planet=`None` | Pass |
| PR-05 | Handles punctuation | `How many moons does Earth have?` | Correct planet + attribute detected | Pass |

## Query Layer
| ID | Test | Input | Expected Result | Status |
|----|------|-------|-----------------|--------|
| QL-01 | Empty input | `""` | Prompts user to specify a planet | Pass |
| QL-02 | Unknown planet | `tell me about something` | Requests planet clarification | Pass |
| QL-03 | Moons query | `how many moons does earth have` | Returns Earth moon count | Pass |
| QL-04 | Mass query | `how massive is neptune` | Returns Neptune mass | Pass |
| QL-05 | Distance query | `distance mars` | Returns Mars distance | Pass |
| QL-06 | Default "everything" | `saturn` | Outputs name, mass, distance, moons | Pass |
| QL-07 | Planet not in data | `how massive is pluto` | Requests planet clarification (by design) | Pass |


## CLI (Manual Tests)
| ID | Test | Steps | Expected Result | Status |
|----|------|-------|-----------------|--------|
| CLI-01 | Program starts | Run `python main.py` | Welcome message and prompt appear | Pass |
| CLI-02 | Quit command | Enter `quit` | Program exits cleanly | Pass |
| CLI-03 | Valid query | Ask Earth moon question | Correct answer printed | Pass |
| CLI-04 | Help command | Enter `help` or `?` | Help text displayed | Pass |

## GUI (Manual Tests)
| ID | Test | Steps | Expected Result | Status |
|----|------|-------|-----------------|--------|
| GUI-01 | GUI launches | Run `python main.py gui` | Window opens | Pass |
| GUI-02 | Ask query | Enter question + click Ask | Output updates with answer | Pass |
| GUI-03 | Enter submits | Press Enter after typing | Output updates | Pass |
| GUI-04 | Quit button | Click Quit | Window closes | Pass |
| GUI-05 | Help button | Click Help | Help text shown | Pass |


