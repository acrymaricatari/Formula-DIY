import math
import random
import json
from collections import Counter #https://www.geeksforgeeks.org/python-collections-module/
with open('teams.json', 'r') as in_file: 
    stats = json.load(in_file)

with open('tracks.json', 'r') as in_file:
    trackList = json.load(in_file)

championshipStandings = []
championshipList = []
champStandings = {}
raceStandings = []
qualiStandings = []
numTop = 5
numMid = 3
numBot = 2
whichRace = 0
weatherMeter = 0 #randomizing between 0-100 to determine weather 
funMeter = 0 #randomizing between 0-100 to determine DNFs

driver1name = ""
driver2name = ""
driverChoice = []

overall = 0 #85 and above is top, 84 to 70 that is mid, and below 70 is bottom. 
#(straightline + drivability)/2
money = 135000000

raceCount = 0 #increase every race to progress thru season

#car customization variables
straightline = 0 #will be good for low skill races, sqrt(overall) * 9
drivability = 0 #will be good for high skill races, (overall/10.5)^2
luck = 0 #lower chances of DNFs, overall - 20

#becomes more expensive the more you buy it
straightlineUpgrade = 10000000 
drivabilityUpgrade = 10000000
luckUpgrade = 10000000
minimumUpgrade = 10000000 

#quali will utilize overall, straightline and drivability, with the latter two
#being affected by the skill level of the track
#the race will utilize overall, straightline, drivability, and luck with the 2nd and 3rd
#being affected by the skill level of the track, and luck affecting DNFs


top = []
midfield = []
backmarkers = []
qualiResult = [] 
raceResult = []
everyDriver = []

def champstan(): #initializes the championship standings
    global championshipStandings
    global raceResult
    global temporary
    generator() #to generate every driver for a list
    temporary = []
    for i in top:
        temporary.append(i)
    for i in midfield:
        temporary.append(i)
    for i in backmarkers:
        temporary.append(i)  
    #print(temporary)
    for i in range(0,20):
        championshipList.append(temporary[i])
    print(championshipList)
    
   
def beginRace(race, laps, weather, aggressive, setup, stops): #generates the results and then the championship results after that
    global raceCount
    global funMeter
    global funWetMeter
    global money
    global intensity
    global skill
    global luck
    yourResults = []
    raceResult.clear()
    qualiResult.clear()
    dnfs = []
    bonus = 0    
    
    generator3()

    #might abandon this for time purposes    
    if weather == "dry":
        funMeter = random.randrange(0,100,1)
        #generator3() #dry race is biased
    elif weather == "wet":
        pass
        #generator4() #wet race is completely random
    
    #supposed to figure out how many people dont finish the race
    if funMeter <= 20:
        for i in range(random.randrange(1,2,1)):
            for z in range(0,19):
                if raceResult[z] == driver1name or raceResult[z] == driver2name:
                    for g in range(0,100):
                        pass
                else:
                    dnfs.append(raceResult[z])
    elif funMeter <= 40:
        for i in range(random.randrange(1,4,1)):
            for z in range(0,19):
                pass
    elif funMeter <= 60:
        for i in range(random.randrange(1,6,1)):
            for z in range(0,19):
                pass
    elif funMeter <= 80:
        for i in range(random.randrange(5,10,1)):
            for z in range(0,19):
                pass
    
    
    for i in range(0,20):
        if raceResult[i] == driver1name or raceResult[i] == driver2name:
            yourResults.append(i+1)
    
    
    print("What an exciting race!")
    print(f"{raceResult[0]} won the race, followed by {raceResult[1]} in second, and {raceResult[2]} in third, rounding off the podium!")
    print(f"Your drivers finished in P{yourResults[0]} and P{yourResults[1]}.")
    
    for i in range(0,1):
        if yourResults[i] == 1:
            bonus = bonus + 50000000
        if yourResults[i] == 2:
            bonus = bonus + 25000000
        if yourResults[i] == 3:
            bonus = bonus + 20000000
        if yourResults[i] == 4:
            bonus = bonus + 17500000
        if yourResults[i] == 5:
            bonus = bonus + 15000000
        if yourResults[i] == 6:
            bonus = bonus + 12500000
        if yourResults[i] == 7:
            bonus = bonus + 10000000
        if yourResults[i] == 8:
            bonus = bonus + 7500000
        if yourResults[i] == 9:
            bonus = bonus + 5000000
        if yourResults[i] == 10:
            bonus = bonus + 2500000
    money = money + bonus

    print(f"Your team has gained a bonus of {bonus:,} euros for your results. Your team now has {money:,} euros. ")        
    
    proceed = input("Enter anything to proceed to the championship standings. ")
    updateStandings()
    
    proceed2 = input("Enter anything to proceed to the next race weekend. ")
    raceCount = raceCount + 1
    if raceCount == 24:
        print("The season has ended!")
        print(f"The 2024 Formula DIY champion is {sortlist[0]}")
        print("Thanks for playing!")
        exit()
    upgrade()
    
    preQuali(trackList["tracks"][raceCount]["name"], trackList["tracks"][raceCount]["skill"])
    

def preRace(race, laps, skill, qualpos1, qualpos2): #prerequisite to the race, figuring out the startegies that will affect the race results
    weather = ""
    weatherMeter = random.randrange(0,10)
    raceResult.clear()
    qualiResult.clear()
    
    if weatherMeter <= 2:
        weather = "wet"
    else:
        weather = "dry"
    
    #presets
    dnf1 = False #dnfs one of your drivers
    dnf2 = False #dnfs two of your drivers
    intensityBetter = False #makes a better result for both if rng for aggressiveness works
    setupBetter = False #makes a better result for both if the setup works towards skill variable
    pitBetter = False
    
    print("--------------------------------------------------------------------------")
    print(f"Welcome to the {race}! This track runs for {laps} laps and is rated as a {skill}/10 in terms of difficulty!")
    print(f"Your drivers will be starting the race from P{qualpos1} and P{qualpos2}.")
    if weather == "wet":
        print("WET WEATHER RACE! It will be interesting to see the chaos!")
        print("--------------------------------------------------------------------------")
        areyoureadykidsayeayecaptain = input(f"Enter anything to begin the race. ")
        wetGenerator("race")
    else: 
        print("--------------------------------------------------------------------------")
        while True:
            intensity = input(f"Would you like your drivers to be aggressive throughout the race? Your team is rated at {luck} for luck. [Y/N]: ").lower()
            if intensity.lower() == "y":
                if random.randrange(0,luck*2,1) <= 40:
                    dnf1 = True
                    if random.randrange(0,luck,1) <= 20:
                        dnf2 = True
                break
            elif intensity.lower() == "n":
                break
            else:
                print("Please only type Y or N.")
        while True:
            setup = input(f"Are you going with a setup prioritizing straightline speed or a setup prioritizing grip? [S/G]: ").lower()
            if setup.lower() == "s":
                if skill <= 7:
                    setupBetter = True
                else:
                    setupBetter = False
                break
            elif setup.lower() == "g":
                if skill > 7:
                    setupBetter = True
                else:
                    setupBetter = False
                break
            else:
                print("Please only type S for straightline speed or G for grip.")
        while True:
            pitstops = input(f"How many times would you like your drivers to pit? Tyres typically make it halfway through the race, but it can also affected by the skill factor. [1/2/3]: ")
            if pitstops.isnumeric() == True: #https://note.nkmk.me/en/python-check-int-float/
                if int(pitstops) >= 1:
                    if (laps/2)*6 <= 150:
                        if int(pitstops) == 1:
                            pitBetter = True
                        else:
                            pitBetter = False
                    elif (laps/2)*6 <= 200:
                        if int(pitstops) == 2:
                            pitBetter = True
                        else:
                            pitBetter = False
                    else:
                        if int(pitstops) == 3:
                            pitBetter = True
                        else:
                            pitBetter = False
                    break
                else:
                    print("Please only type a number that is at least 1.")
            else:
                print("Please only type a number that is at least 1.")
        areyoureadykidsayeayecaptain = input(f"Enter anything to begin the race. ")
        beginRace(race, laps, skill, intensityBetter, setupBetter, pitBetter)
    
def startSeason(): #the starting function for the game, everything comes from this
    global driverChoice
    global driver1name
    global driver2name
    global straightline
    global drivability
    global luck
    global overall
    realDrivers = ""
    #champstan()
    print("Welcome to Formula DIY! This is a prestigious championship where you can manage a racing team and bring them to glory!")
    print("This is the team list. Please type the number corresponding to the team that you would like to manage.")
    print("Tip: For a more fun experience, try choosing a team low in the standings!")
    print("[1] -  Red Bull [Overall: 94]")
    print("[2] -  Ferrari [Overall: 92]")
    print("[3] -  McLaren [Overall: 89]")
    print("[4] -  Mercedes [Overall: 87]")
    print("[5] -  Aston Martin [Overall: 85]")
    print("[6] -  Haas [Overall: 78]")
    print("[7] -  VCARB [Overall: 75]")
    print("[8] -  Sauber [Overall: 72]")
    print("[9] -  Williams [Overall: 68]")
    print("[10] -  Alpine [Overall: 60]")
    while True:
        newTeam = input("Team choice: ")
        if newTeam.isnumeric() == True: #https://note.nkmk.me/en/python-check-int-float/
            if int(newTeam) >= 1:
                break
            else:
                print("Please only type a number that is at least 1.")
        else:
            print("Please only type a number that is at least 1.")
    teamChoice = stats["teams"][int(newTeam)-1]["name"]
    overall = stats["teams"][int(newTeam)-1]["overall"]
    straightline = round((math.sqrt(overall)*9),0)
    drivability = round((overall/10.5)**2,0)
    luck = round((overall-20),0)
    duplicateDriver = False
    print(f"Great choice! You will now be managing {teamChoice} for this season!")
    # removed feature
    # while True:
    #     realDrivers = input(f"Would you like the real life drivers in your lineup? [Y/N]: ")
    #     if realDrivers.lower() == "y" or realDrivers.lower() == "n":
    #         break
    #     else:
    #         print("Please only type Y or N.")
    # if realDrivers.lower() == "n":
    #     while True:
    #         driver1name = input(f"Enter the name of your first driver. ").strip()
    #         driver2name = input(f"Enter the name of your second driver. ").strip()
    #         duplicateDriver = False
    #         for i in range (len(stats["teams"])):
    #             for j in range (2):
    #                 if (i != int(newTeam) - 1):
    #                     if driver1name.lower() == stats["teams"][i]["drivers"][j].lower() or driver2name.lower() == stats["teams"][i]["drivers"][j].lower():
    #                         duplicateDriver = True
    #         if driver1name.lower() == driver2name.lower():
    #             duplicateDriver = True
    #         if duplicateDriver == False:
    #             driverChoice[0] = driver1name
    #             driverChoice[1] = driver2name
    #             print(f"Good choice! {driverChoice[0]} and {driverChoice[1]} will be driving for you! ")
    #             break
    #         else:
    #             print("Duplicate driver names. Please retry.")
    # else:
    #     driverChoice = stats["teams"][int(newTeam)-1]["drivers"]
    #     print(f"Good choice! {driverChoice[0]} and {driverChoice[1]} will be driving for you! ")
    #     driver1name = driverChoice[0]
    #     driver2name = driverChoice[1]
    driverChoice = stats["teams"][int(newTeam)-1]["drivers"]
    print(f"{driverChoice[0]} and {driverChoice[1]} will be driving for you! ")
    driver1name = driverChoice[0]
    driver2name = driverChoice[1]
    print("As a heads up, every season, you are given 135,000,000 euros to use towards upgrading the car, along with earning bonuses for good finishes. However, you are limited to two upgrades per weekend.")
    while True:
        areyoureadykidsayeayecaptain = input(f"With that out of the way, are you ready to manage {teamChoice} to glory? [Y/N]: ")
        if areyoureadykidsayeayecaptain.lower() == "y":
            print("Wonderful! May the best team win.")
            break
        elif areyoureadykidsayeayecaptain.lower() == "n":
            print("A shame. Feel free to play when you would like.")
            quit()
        else:
            print("Please only type Y or N.")
    
    #season starts in bahrain
    preQuali(trackList["tracks"][raceCount]["name"], trackList["tracks"][raceCount]["skill"])
    #preRace(trackList["tracks"][raceCount]["name"], trackList["tracks"][raceCount]["laps"], trackList["tracks"][raceCount]["skill"], 3, 4)
    
def preQuali(race, skill): #just a prerequisite to starting quali; providing context
    weather = ""
    weatherMeter = random.randrange(0,10)
    if weatherMeter <= 2:
        weather = "wet"
    else:
        weather = "dry"
    print("--------------------------------------------------------------------------")
    print(f"Race {raceCount+1}: Qualifying for the {race}")
    print(f"This track is rated {skill}/10 for difficulty among drivers.")
    print("--------------------------------------------------------------------------")
    if weather == "dry":
        print(f"Your car is rated at {overall}, with {drivability} for drivability and {straightline} for straightline speed.")
    else: 
        print("It has begun raining! The entire grid will be shaken up for this qualifying session!")
    areyoureadykidsayeayecaptain = input(f"Enter anything to proceed to qualifying. ")
    quali(weather)
    
            
def quali(weather): #figures out where the drivers start the race
    if weather == "wet":
        wetGenerator("quali")
        print("What an absolutely crazy wet-weather qualifying session!")
    if weather == "dry":
        generator2()
        print("A great qualifying performance by these teams in the dry!")
    print(f"{qualiResult[0]} stuck it on pole, followed by {qualiResult[1]} in second, and {qualiResult[2]} in third!")  
    yourResults = []
    for i in range(0,20):
        if qualiResult[i] == driver1name or qualiResult[i] == driver2name:
            yourResults.append(i+1)
    print(f"Your drivers qualified in P{yourResults[0]} and P{yourResults[1]}.")
    
    proceed = input("Enter anything to proceed to the race. ")
    preRace(trackList["tracks"][raceCount]["name"], trackList["tracks"][raceCount]["laps"], trackList["tracks"][raceCount]["skill"], yourResults[0], yourResults[1])

def upgrade(): #upgrade system that incrases the drivability, straightline speed, and luck
    while True:
        global money
        global drivability
        global straightline
        global luck
        global drivabilityUpgrade
        global straightlineUpgrade
        global luckUpgrade
        global minimumUpgrade
        proceed = ""
        upgradeCount = 0
        
        list = [drivabilityUpgrade, straightlineUpgrade, luckUpgrade] #creating the minimum upgrade value
        list.sort()
        minimumUpgrade = list[0]
        answer = input(f"Would you like to upgrade your car for the next race? You have {money:,} euros left. [Y/N]: ")
        if answer.lower() == "y":
            if proceed.lower() != "n":
                while upgradeCount < 2:
                    if money >= minimumUpgrade: #UPGRADE PRICES BY 10000000 EVERY TIME IT IS BOUGHT
                        while True:
                            print("-----------------------------------------------------------------")
                            print("UPGRADE LIST")
                            print(f"1) Increased Aerodynamics and Grip [€{drivabilityUpgrade:,}] (Better for higher skilled tracks)")
                            print(f"2) Increased Engine Power [€{straightlineUpgrade:,}] (Better for lower skilled tracks)")
                            print(f"3) Lucky Charm [€{luckUpgrade:,}] (Reduces chances of not finishing)")
                            print("-----------------------------------------------------------------")
                            upgradeChoice = input("Which upgrade would you like for your car? [1/2/3]: ")
                            if upgradeChoice.isnumeric() == True: #https://note.nkmk.me/en/python-check-int-float/
                                if int(upgradeChoice) == 1:
                                    if money >= drivabilityUpgrade:
                                        if drivability < 100:    
                                            upgradeCount = upgradeCount + 1
                                            money = money - drivabilityUpgrade
                                            drivabilityUpgrade = drivabilityUpgrade + 10000000
                                            drivability = drivability + 2
                                            if drivability > 100:
                                                drivability = 100
                                            print(f"Upgrade Successful! The drivability of your car has been increased to {drivability}.")
                                        else:
                                            print("You have maxed out your drivability upgrade! Feel free to choose another upgrade instead.")
                                elif int(upgradeChoice) == 2:
                                   if money >= straightlineUpgrade:
                                        if straightline < 100:    
                                            upgradeCount = upgradeCount + 1
                                            money = money - straightlineUpgrade
                                            straightlineUpgrade = straightlineUpgrade + 10000000
                                            straightline = straightline + 2
                                            if straightline > 100:
                                                straightline = 100
                                            print(f"Upgrade Successful! The straightline speed of your car has been increased to {straightline}.")
                                        else:
                                            print("You have maxed out your straightline speed upgrade! Feel free to choose another upgrade instead.")
                                elif int(upgradeChoice) == 3:
                                   if money >= luckUpgrade:
                                        if luck < 100:    
                                            upgradeCount = upgradeCount + 1
                                            money = money - luckUpgrade
                                            luckUpgrade = luckUpgrade + 10000000
                                            luck = luck + 2
                                            if luck > 100:
                                                luck = 100
                                            print(f"Upgrade Successful! Your team's luck has been increased to {luck}.")
                                        else:
                                            print("You have maxed out your luck upgrade! Feel free to choose another upgrade instead.")
                                else:
                                    print("Please only type a number that is between 1 and 3.")
                            else:
                                print("Please only type a number that is between 1 and 3.")
                            while True:
                                if upgradeCount != 2:
                                    proceed = input(f"Would you like to upgrade your car again? You have used {upgradeCount}/2 of your upgrades. [Y/N]: ")
                                    if proceed.lower() == "y":
                                        break
                                    elif proceed.lower() == "n":
                                        print("Advancing to next race weekend...")
                                        return
                                        
                                    else:
                                        print("Please only type Y or N.")
                                else: 
                                    print(f"Your upgrade limit has been reached. Your balance is {money:,} euros.")
                                    print("Advancing to next race weekend...")
                                    return
            #else:
            #    print("Your money is not sufficient for upgrades. The minimum cost for upgrades is 10000000.")
        elif answer.lower() == "n":
            break
        else:
            print("Please only type Y or N.")

def wetGenerator(session): #mainly a random generator that determines either the results of the quali or race
    global raceCount
    global money
    global top
    global midfield
    global backmarkers
    global overall
    global everyDriver
    global qualiResult
    global raceResult
    bonus = 0
    combined = []
    yourResults = []
     
    generator()
    for i in top:
        combined.append(i)
    for i in midfield:
        combined.append(i)
    for i in backmarkers:
        combined.append(i)
    random.shuffle(combined)
    
    if session == "quali":
        for h in range(0,len(combined)):
            if combined[h] not in qualiResult:
                qualiResult.append(combined[h])
        print("-----------------------------------------------------------------")
        print("-----------------------------------------------------------------")
        print("-----------------------------------------------------------------")
        therace = trackList["tracks"][raceCount]["name"]
        print(f"{therace} Qualifying Results")

        for i in range(0,20):
            print(f"{i+1}) {qualiResult[i]}")
        
    
    if session == "race":
        for h in range(0,len(combined)):
            if combined[h] not in raceResult:
                raceResult.append(combined[h])
        print("-----------------------------------------------------------------")
        print("-----------------------------------------------------------------")
        print("-----------------------------------------------------------------")
        therace = trackList["tracks"][raceCount]["name"]
        print(f"{therace} Race Results")
        
        for i in range(0,20):
            print(f"{i+1}) {raceResult[i]}")
            
        for i in range(0,20):
            if raceResult[i] == driver1name or raceResult[i] == driver2name:
                yourResults.append(i+1)
    
    
        print("What a crazy wet-weather race!")
        print(f"{raceResult[0]} won the race, followed by {raceResult[1]} in second, and {raceResult[2]} in third, rounding off the podium!")
        print(f"Your drivers finished in P{yourResults[0]} and P{yourResults[1]}.")

        for i in range(0,1):
            if yourResults[i] == 1:
                bonus = bonus + 50000000
            if yourResults[i] == 2:
                bonus = bonus + 25000000
            if yourResults[i] == 3:
                bonus = bonus + 20000000
            if yourResults[i] == 4:
                bonus = bonus + 17500000
            if yourResults[i] == 5:
                bonus = bonus + 15000000
            if yourResults[i] == 6:
                bonus = bonus + 12500000
            if yourResults[i] == 7:
                bonus = bonus + 10000000
            if yourResults[i] == 8:
                bonus = bonus + 7500000
            if yourResults[i] == 9:
                bonus = bonus + 5000000
            if yourResults[i] == 10:
                bonus = bonus + 2500000
        money = money + bonus

        print(f"Your team has gained a bonus of {bonus:,} euros for your results. Your team now has {money:,} euros. ")        

        proceed = input("Enter anything to proceed to the championship standings. ")
        updateStandings()
        #champstan("finish")

        proceed2 = input("Enter anything to proceed to the next race weekend. ")
        raceCount = raceCount + 1
        if raceCount == 24:
            print("The season has ended!")
            print("Thanks for playing!")
            exit()
        upgrade()

        preQuali(trackList["tracks"][raceCount]["name"], trackList["tracks"][raceCount]["skill"])

def generator2(type = "all"): #biased list that generates the list for qualifying
    #this creates multiple lists that create multiple appearances of drivers in order to sort them into fast categories
    #which in turn gets compiled into one big list that becomes randomly shuffled, and that becomes the results
    global top
    global midfield
    global backmarkers
    global overall
    global everyDriver
    global qualiResult
    newTop = []
    newMid = []
    newBot = []
    combined = []
    if type == "all":
        drivers = [p['drivers'] for p in stats['teams']]
    
    generator() #to generate every driver for a list
    for i in top:
        everyDriver.append(i)
    for i in midfield:
        everyDriver.append(i)
    for i in backmarkers:
        everyDriver.append(i)    

    
    for z in range(0,numTop): #algorithm to make drivers more likely to be faster
        for i in drivers[z]:
            for w in stats['teams']:
                if w["id"] == z+1:
                    overall = w["overall"]
                    #print(overall)
                    for gg in range(0,overall**2):
                        top.append(i)
    
    #print(top)
    topRandom = list(top)
    random.shuffle(topRandom)
    
    #TOP SECOND RANDOMIZER
    for c in range(0,numTop*2): #randomize closer
        j = 20
        randoGen = random.randrange(0, len(topRandom),1)
        #print(top[randoGen])
        #print("test right here")
        for topRandom[randoGen] in topRandom:
            if topRandom[randoGen] not in newTop:
                j=j-1
                newTop.append(topRandom[randoGen])
                #print(len(newTop))
                for g in range(0,j**2):
                    combined.append(topRandom[randoGen])
    

    for z in range(numTop+1,numMid+numTop): #algorithm to make drivers more likely to be faster
        for i in drivers[z]:
            for w in stats['teams']:
                if w["id"] == z+1:
                    overall = w["overall"]
                    #print(overall)
                    for gg in range(0,overall**2):
                        midfield.append(i)
    midRandom = list(midfield)
    random.shuffle(midRandom)
    
    #MID SECOND RANDOMIZER
    for c in range(0,numMid*2): #randomize closer
        j = 8
        randoGen = random.randrange(0, len(midRandom),1)
        #print(top[randoGen])
        #print("test right here")
        for midRandom[randoGen] in midRandom:
            if midRandom[randoGen] not in newMid:
                j=j-1
                newMid.append(midRandom[randoGen])
                #print(len(newTop))
                for g in range(0,j**2):
                    combined.append(midRandom[randoGen])
    
    
                    
    for z in range(numMid+numTop,numBot+numMid+numTop): #algorithm to make drivers more likely to be faster
        for i in drivers[z]:
            for w in stats['teams']:
                if w["id"] == z+1:
                    overall = w["overall"]
                    #print(overall)
                    for gg in range(0,overall**2):
                        backmarkers.append(i)
    botRandom = list(backmarkers)
    random.shuffle(botRandom)
    
    #BOT SECOND RANDOMIZER
    for c in range(0,numBot*2): #randomize closer
        j = 6
        randoGen = random.randrange(0, len(botRandom),1)
        #print(top[randoGen])
        #print("test right here")
        for botRandom[randoGen] in botRandom:
            if botRandom[randoGen] not in newBot:
                j=j-1
                newBot.append(botRandom[randoGen])
                #print(len(newTop))
                for g in range(0,j**2):
                    combined.append(botRandom[randoGen])
                
    #THIRD FINAL RANDOMIZER
    random.shuffle(combined)
    for h in range(0,len(combined)):
        #for z in everyDriver:
        if combined[h] not in qualiResult:
            qualiResult.append(combined[h])
            
    
    
    #print(midfield)
    #print(backmarkers)
    print("-----------------------------------------------------------------")
    print("-----------------------------------------------------------------")
    print("-----------------------------------------------------------------")
    #print("NEW TOP")
    #print(newTop)
    #print("NEW MID")
    #print(newMid)
    #print("NEW BOT")
    #print(newBot)
    therace = trackList["tracks"][raceCount]["name"]
    #print("COMBINED")
    #print(combined)
    #print("FINAL RESULT")
    print(f"{therace} Qualifying Results")
    
    for i in range(0,20):
        print(f"{i+1}) {qualiResult[i]}")
    #print(qualiResult)
    #print("EVERY DRIVER")
    #print(everyDriver)
    

def generator3(type = "all"): #use this for the race
    #this creates multiple lists that create multiple appearances of drivers in order to sort them into fast categories
    #which in turn gets compiled into one big list that becomes randomly shuffled, and that becomes the results
    global top
    global midfield
    global backmarkers
    global overall
    global drivability
    global straightline
    global luck
    
    global everyDriver
    global qualiResult
    newTop = []
    newMid = []
    newBot = []
    combined = []
    if type == "all":
        drivers = [p['drivers'] for p in stats['teams']]
    
    generator() #to generate every driver for a list
    for i in top:
        everyDriver.append(i)
    for i in midfield:
        everyDriver.append(i)
    for i in backmarkers:
        everyDriver.append(i)    

    
    for z in range(0,numTop): #algorithm to make drivers more likely to be faster
        for i in drivers[z]:
            for w in stats['teams']:
                if w["id"] == z+1:
                    overall = w["overall"]
                    #print(overall)
                    for gg in range(0,overall**2):
                        top.append(i)
    
    #print(top)
    topRandom = list(top)
    random.shuffle(topRandom)
    
    #TOP SECOND RANDOMIZER
    for c in range(0,numTop*2): #randomize closer
        j = 20
        randoGen = random.randrange(0, len(topRandom),1)
        #print(top[randoGen])
        #print("test right here")
        for topRandom[randoGen] in topRandom:
            if topRandom[randoGen] not in newTop:
                j=j-1
                newTop.append(topRandom[randoGen])
                #print(len(newTop))
                for g in range(0,j**2):
                    combined.append(topRandom[randoGen])
    

    for z in range(numTop+1,numMid+numTop): #algorithm to make drivers more likely to be faster
        for i in drivers[z]:
            for w in stats['teams']:
                if w["id"] == z+1:
                    overall = w["overall"]
                    #print(overall)
                    for gg in range(0,overall**2):
                        midfield.append(i)
    midRandom = list(midfield)
    random.shuffle(midRandom)
    #for c in range(0,numTop*2):
    #    randoGen = random.randrange(0, len(midRandom),1)
    #    for midRandom[randoGen] in midRandom:
    #        if midRandom[randoGen] not in newMid:
    #            newMid.append(midRandom[randoGen])
    #            combined.append(midRandom[randoGen])
    
    #MID SECOND RANDOMIZER
    for c in range(0,numMid*2): #randomize closer
        j = 8
        randoGen = random.randrange(0, len(midRandom),1)
        #print(top[randoGen])
        #print("test right here")
        for midRandom[randoGen] in midRandom:
            if midRandom[randoGen] not in newMid:
                j=j-1
                newMid.append(midRandom[randoGen])
                #print(len(newTop))
                for g in range(0,j**2):
                    combined.append(midRandom[randoGen])
    
    
                    
    for z in range(numMid+numTop,numBot+numMid+numTop): #algorithm to make drivers more likely to be faster
        for i in drivers[z]:
            for w in stats['teams']:
                if w["id"] == z+1:
                    overall = w["overall"]
                    #print(overall)
                    for gg in range(0,overall**2):
                        backmarkers.append(i)
    botRandom = list(backmarkers)
    random.shuffle(botRandom)
    
    #BOT SECOND RANDOMIZER
    for c in range(0,numBot*2): #randomize closer
        j = 6
        randoGen = random.randrange(0, len(botRandom),1)
        #print(top[randoGen])
        #print("test right here")
        for botRandom[randoGen] in botRandom:
            if botRandom[randoGen] not in newBot:
                j=j-1
                newBot.append(botRandom[randoGen])
                #print(len(newTop))
                for g in range(0,j**2):
                    combined.append(botRandom[randoGen])
                
    #THIRD FINAL RANDOMIZER
    random.shuffle(combined)
    for h in range(0,len(combined)):
        #for z in everyDriver:
        if combined[h] not in raceResult:
            raceResult.append(combined[h])
            
    
    
    #print(midfield)
    #print(backmarkers)
    print("-----------------------------------------------------------------")
    print("-----------------------------------------------------------------")
    print("-----------------------------------------------------------------")
    therace = trackList["tracks"][raceCount]["name"]
    print(f"{therace} Race Results")
    
    for i in range(0,20):
        print(f"{i+1}) {raceResult[i]}")
    #print(raceResult)
    #print("EVERY DRIVER")
    #print(everyDriver)

def updateStandings():
    global temporary
    global raceResult
    global sortlist
    #will use the collections module to sort lists depending on frequency of elements to create standings
    global championshipList
    for g in range(0, 25):
        championshipList.append(raceResult[0])
    for g in range(0, 18):
        championshipList.append(raceResult[1])
    for g in range(0, 15):
        championshipList.append(raceResult[2])
    for g in range(0, 12):
        championshipList.append(raceResult[3])
    for g in range(0, 10):
        championshipList.append(raceResult[4])
    for g in range(0, 8):
        championshipList.append(raceResult[5])
    for g in range(0, 6):
        championshipList.append(raceResult[6])
    for g in range(0, 4):
        championshipList.append(raceResult[7])
    for g in range(0, 2):
        championshipList.append(raceResult[8])
    championshipList.append(raceResult[9])   
     
    champsort = Counter(championshipList)
    sortlist = sorted(championshipList, key = lambda x: (-champsort[x], x))
    sortlist = Counter(sortlist)
    count = 0
    print(f"Championship Standings after Race {raceCount+1}")
    for i, score in sortlist.items():
        count = count+1
        print(f"{count}) {i}: {score-1}")

def generator(type = "all"): #just to generate the driver lists for certain functions
    global top
    global midfield
    global backmarkers
    global drivers
    if type == "all":
        drivers = [p['drivers'] for p in stats['teams']]
    
    for z in range(0,numTop):
        for i in drivers[z]:
            top.append(i)
    for z in range(numTop,numTop+numMid):
        for i in drivers[z]:
            midfield.append(i)
    for z in range(numTop+numMid,numTop+numMid+numBot):
        for i in drivers[z]:
            backmarkers.append(i)

startSeason()