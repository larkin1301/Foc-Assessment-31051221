import sys

from infrastructure.csv_loader import load_space_from_csv
from query.query_layer import QueryLayer
from ui.cli_ui import CLI
from ui.gui_ui import GUI

def main():

    space = load_space_from_csv("sampledata/planets.csv")
    query = QueryLayer(space)

    # UI selection

    if len(sys.argv) > 1 and sys.argv[1].lower() == "gui":
            ui = GUI(query)
    else:
        ui = CLI(query)
    
    ui.mainloop()


if __name__ == "__main__":
    main()