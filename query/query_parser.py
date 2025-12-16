def normalise(text):
    if not text:
        return ""
    
    text = text.lower()
    for ch in ".,!?<>-_=/\\|(){}[]":
        text = text.replace(ch, "")
    return text

PLANET_NAMES = {"mercury", "venus", "earth", "mars", "jupiter", "saturn", "uranus", "neptune"}
KEYWORDS = {
    "moons" : ["moon", "moons"],
    "mass" : ["mass", "heavy", "massive"],
    "distance" : ["distance", "far", "from the sun"] 
}

def parse(text):
    text = normalise(text)

    planet = None
    for name in PLANET_NAMES:
        if name in text:
            planet = name
            break
    
    attribute = None
    for key, keywords in KEYWORDS.items():
        for item in keywords:
            if item in text:
                attribute = key
                break
        if attribute:
            break
    
    if "everything" in text or "tell me about" in text:
        attribute = all
    
    return {"planet" : planet,
            "attribute" : attribute,
            "text" : text
        }