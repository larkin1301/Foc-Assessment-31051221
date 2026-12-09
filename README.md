FoC Assessment Submission

# Overview

In the context of a software which serves data regarding the planets in our solar system, I have displayed suitable control flow techniques within software development and implemented an optional UI layer for the project.
The software also features a super basic semantic conversational query method, in which the user can ask a question, "how big is pluto?", "how many moons does mars have?" and the software performs rudimentary feature extraction to deliver accurate information.

## Features
 - Semantic search via feature extraction
 - Optional GUI layer
 - Demonstration of separation of concerns
 - Pytest unit test available

## Technologies Used
 - Python
 - TKInter for GUI

## Screenshots / Demo
Screenshots, GIFs or a link to a live demonstration.

## Getting Started
When you launch the program and supply the term 'gui', you'll get the tkinter gui, if you launch with no cmd line args then cli is default.<br>
'python main.py gui' -> gui<br>
'python main.py' -> cli

## Usage
If you query the app for only a planet name you'll get all info for the planet, if your query includes an attribute, i.e. 'moons',
you'll get the planet's info specifically related to the moons.

## Testing

You can run pytest in the project root for the unit tests. UI tests were done manually.

