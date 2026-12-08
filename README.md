# Formula DIY
(Created in May 2024)
## Features

- Full simulation of the 2024 Formula One World Championship season
- Managing your own Formula One team with your choice of the teams and drivers of the 2024 season
- Qualifying and Race simulation results based on algorithms affected by team performance
- Track difficulty changing the results of the simulations
- Three levels of car strength (Overall, Drivability, Straightline Speed)
- Wet weather races
- Championship Standings + Points
- Upgrade system, which can help with car performance and RNG
- Race strategy (Aggressive, Setup Style, Pit Stops)

## How It Works

Formula DIY heavily utilizes biased and non-biased randomizers, where each choice – car performance, strategy, upgrades – directly affect how the randomizers receives its values. For example, going through the upgrade phase will increase one of three variables, whether that be drivability, straightline speed, or luck. The drivability stat increases the chances of a higher finish on lower-skill tracks, and the straightline speed stat increases the chances on higher-skill tracks. The luck stat increases the chances of DNFs. Now, more variables affect the finishing order, like team and driver overall skill, but at the end of the day, finishing order is decided through a generator that takes in all of these variables and takes "random" values from the biased list. The biased list is created by appending multiple duplicates of the same driver, where the number of duplicates is decided on all of the extra variables. One at a time, the program takes a random index of the drivers in that list and creates the finishing order. For all 24 qualifying sessions and 24 race sessions, this cycle is constantly repeated as the user makes their decisions on how to better their chances, or in other words, manipulate the algorithm in their favor.

## Tech Stack

- **Language:** Python
- **Libraries:** Math, Random, JSON, Collections (Counter)
- **External tools:** No external tools

## Setup

To get the program, clone the repository into your system.

```bash
git clone https://github.com/acrymaricatari/Formula-DIY
```

## Usage

To run the program, follow these commands:

### Windows
```bash
cd Formula-DIY
python formulaOneManager.py
```
### Mac/Linux
```bash
cd Formula-DIY
python3 formulaOneManager.py
```

## Future Plans
- [ ] Optimize randomization/simulation algorithm; the current algorithm creates a bit of an unnecessarily complex way of conducting its simulation
- [ ] Adding a GUI
- [ ] Mid-race strategy
- [ ] Driver transfers
- [ ] Changing power supply manufacturers
- [ ] Fix outstanding bugs; this project is more than 2 years old, and my programming approach has developed as time went on. Formula DIY has been uploaded to GitHub for archival purposes and to act as a trip down memory lane in my programming journey.
      
## Author

Colin Sirait
- https://github.com/acrymaricatari
- https://www.linkedin.com/in/colinsirait/
