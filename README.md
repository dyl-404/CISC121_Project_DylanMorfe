# Final Project - Bacterial Growth Simulator

**CISC-121 | Queen's University**

## Demo

[Watch the Project Demonstration]([https://github.com/dyl-404/CISC121_Project_DylanMorfe/blob/master/20261212_223401.mp4])

## Project Description

Bacterial Growth Simulator is a Python program that simulates bacterial growth in a petri dish. Its purpose is to educate
user on the ideal conditions for bacterial growth using an interactive simulator.

## Screenshots

*Figure 1: Main application interface.*
<img width="400" height="700" alt="interface" src="Screenshots/Screenshot1.png">

*Figure 2: Example of initial state.*
<img width="400" height="700" alt="initial" src="Screenshots/Screenshot2.png">

*Figure 3: Example of simulation running.*
<img width="400" height="700" alt="simulation" src="Screenshots/Screenshot3.png">

## Features

- User interaction by placing and choosing bacteria.
- Animate bacterial growth.
- Implement survivability conditions for each species.
- User manipulation of survivability markers.
- Reset the petri dish to its original state.


## Technologies Used

- Python
- Tkinter

## Installation and Running the Application

### Prerequisites

- Python 3
- Tkinter

### Step 1: Clone the repository

`git clone https://github.com/dyl404/CISC121_Project_DylanMorfe`

### Step 2: Run the application

`python BacterialGrowthSim.py`

No additional packages are required.

## Lessons Learned

During programing application I faced a number of challenges. The main challenges I faced were: 

- Recording each bacteria
- Deciding the survivability markers
- Having the bacteria respond to the change of survivability markers

For recording the bacteria, originally I had it so to update the canvas it would delete the prior and create a new shape.
However, I realized that it would be inefficient and that recording the bacteria for each tick would be more complicated.

Deciding on survivability markers were hard for me as initially I had thought to make it more complex, with a slowing growth
rate the farther conditions are from the ideal as well as a freeze condition as bacteria actually die in higher temperatures
compared to lower ones. After brainstroming and consulting large language models I ended up with simpler survivability.

I had a rough time with having the bacteria respond to the change of survivability markers, however after a long time I 
realized that it was a simple bug. I had only gotten the values of the sliders once leading to 0 responsiveness. 

### Test Cases

| Test Case | Expected Result | Initial Result | Final Status |
|---|---|---|---|
| Place a bacteria | Circle appears  | Successful | Pass |
| Animate growth | Circles grow/change color | Only grew/Only died  | Fixed |
| Live manipulation of markers | Change growth of circles | No change | Fixed |
| Reset dish | Clears all circles | Successful | Pass |

When testing and debugging my program I used the following startegies:

- Black-box testing
- Boundary testing
- Unit testing
- Negative testing
- System testing

## Opportunities

In the future, I would like to extend this application by:

- Having a freeze state
- Actually slow down growth rate the farther conditions are from ideal
- Detail the species and their ideals
- Implement crowding markers
- Implement antibiotics

## Wins

- I expanded my knowledge of tkinter particularly with learning canvas
- I had made it more complex and made a better ux with canvas compared to my inital ideas of just using grid


## Acknowledgements

- Icon & Info button sourced from Icon-Icons.com 
- Sources of information embeded into the code
- Large language models when debugging code 
