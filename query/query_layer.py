from query import query_parser

# Class will always return a string for simple handling by ui layers.

class QueryLayer:
    def __init__(self, space):
        self.space = space

    def handle(self, text):
        parsed = query_parser.parse(text)
        # print("DEBUG in parse: ", parsed)

        planet_name = parsed["planet"]
        attribute = parsed["attribute"]
        # raw = parsed["text"]

        if not planet_name:
            return f"Please specify a planet."

        planet = self.space.get(planet_name)
        if not planet:
            return f"Unable to find {planet_name.title()}."
        
        if attribute == "moons":
            if not planet.moons:
                return f"{planet.name} has no moons."
            
            moon_names = [moon.name for moon in planet.moons]
            moons_text = ", ".join(moon_names)

            return f"{planet.name} has {planet.count_moons()} moons. These are: {moons_text}"
        
        if attribute == "mass":
            return f"{planet.name} has a mass of {planet.mass} * 10^24 kg."
        
        if attribute == "distance":
            return f"{planet.name} is {planet.distance} AU from the sun."
        
        # default, all info for planet
        moon_names = [moon.name for moon in planet.moons]
        moons_text = ", ".join(moon_names)

        return (
            f"{planet.name}\n"
            f"Mass: {planet.mass} * 10 ^24 kg.\n"
            f"Distance from the nearest star: {planet.distance} AU\n"
            f"Moons: {planet.count_moons()} - {moons_text}."
        )
    
    def print_prompt(self):
        return f"Ask a question:"

    def print_welcome(self):
        return f"{"-" * 8} Welcome to the Planet App {"-" * 8}\n Type 'quit' to close or '?' for help."

    def print_help(self):
        return "Ask a question about any of the stored data, use keywords like 'mass', 'distance' or 'moons'."