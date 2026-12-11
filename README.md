# Solar System Explorer

A modular Python application for exploring information about the planets in our solar system. The application supports both command-line and graphical interfaces, alongside a basic natural-language query system that extracts relevant features from user questions.

## Features

- **Planet information:** Retrieve information about planets in the solar system.
- **Natural-language queries:** Ask simple questions such as `How big is Venus?` or `How many moons does Mars have?`.
- **Feature extraction:** Identify relevant terms and attributes within user queries to return more targeted information.
- **Command-line interface:** Interact with the application directly through the terminal.
- **Graphical user interface:** Optional GUI built using Tkinter.
- **Modular architecture:** Separate application responsibilities across domain, infrastructure, query, and UI components.
- **Unit testing:** Automated tests implemented using pytest.

## Technologies

- Python
- Tkinter
- pytest

## Project structure

```text
solar-system-explorer/
│
├── domain/          # Core domain logic
├── infrastructure/  # Supporting infrastructure
├── query/           # Query processing and feature extraction
├── sampledata/      # Sample application data
├── tests/           # Automated tests
├── ui/              # Graphical user interface
│
├── main.py          # Application entry point
└── README.md
```

## Screenshots

### GUI
![GUI](images\default.png)

![Valid Question](images\valid_question_2.png)

![Another Question](images\valid_question.png)

## Getting started

### Prerequisites

- Python 3
- pip
- pytest (for running tests)

Tkinter is included with many standard Python installations. Some Linux distributions require it to be installed separately.

### Running the application

Clone the repository:

```bash
git clone https://github.com/larkin1301/solar-system-explorer.git
cd solar-system-explorer
```

Launch the command-line interface:

```bash
python main.py
```

Launch the graphical interface:

```bash
python main.py gui
```

The command-line interface is the default when no arguments are supplied.

## Example queries

The application supports queries about planets and their attributes.

Examples:

- `Mars`
- `How many moons does Mars have?`
- `How big is Venus?`

A query containing only a planet name returns general information. Including an attribute narrows the response to the relevant information.

## Testing

Run the automated tests from the project root:

```bash
python -m pytest
```

The automated tests cover the application's unit-level functionality. The graphical interface has been tested manually.

## Architecture

The project uses separation of concerns to organise its functionality into distinct components:

- **Domain:** Core application concepts and logic.
- **Infrastructure:** Supporting implementation details.
- **Query:** Processing user questions and extracting relevant features.
- **UI:** User-facing interface components.

This structure helps keep the application organised and makes individual components easier to maintain and test.

## Limitations

- The query system uses basic feature extraction rather than a trained natural-language-processing model.
- Query interpretation is limited to the patterns and attributes supported by the application.
- GUI testing is currently manual rather than automated.

## Future improvements

Potential extensions include:

- More flexible natural-language query interpretation.
- Additional astronomical information and attributes.
- Automated GUI testing.
- Improved handling of ambiguous or unsupported questions.
