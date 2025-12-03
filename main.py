import sys
import pandas as pd
from planets import Planets
from cli_ui import CLI
from gui_ui import GUI

def main():
    planets = Planets()
    df = planets.get_data()

    if len(sys.argv) > 1:
        if sys.argv[1].lower() == "gui":
            ui = GUI(planets)
    else:
        ui = CLI(planets)
    
    ui.mainloop()

    #show_data(df)

if __name__ == "__main__":
    main()