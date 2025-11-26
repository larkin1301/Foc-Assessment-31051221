import pandas as pd
import sys
from planets import Planets # Import the class, not the module

class CLI:
    def __init__(self, planets: Planets):
        self.planets = planets
    
    def _welcome_message(self) -> None:
        print()
        print("-" * 8, " Welcome to the Planet App ", "-" * 8)

    def _print_menu(self) -> None:
        print("You may choose from the following or ask a question.\n\n" \
        "1) Show all data.\n" 
        "2) Data about a specific planet.\n\n"
        "0) To Exit.\n\n")

    def _data_by_planet(self, user_input : str) -> None:
        string_input = user_input.split(" ")
    
    def _question(self, user_input: str) -> None:
        # derive topic

        # derive subject
        print("_question")
        pass
    
    def _control_flow(self, user_input: str) -> None:
        match user_input:
            case "1":
                print(self.planets.get_data())
            case "2":
                self._data_by_planet(user_input)
            case "0":
                sys.exit(0)
            case _:
                self._question(user_input)

    def mainloop(self) -> None:
        self._welcome_message()

        while True:
            self._print_menu()
            user_input = input("> ").strip()
            self._control_flow(user_input)