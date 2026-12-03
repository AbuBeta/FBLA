import lib
from time import sleep
import random #im feeling random today
import os



# hiya
lib.greet()
print("")
print("")

#VARIABLES AND INITIALIZERS
player = lib.Player()
lib.osinit()
parkNames = [] #stores park names
playerLoadLoopBool = True
while playerLoadLoopBool == True:
    playerLoadString = input("Have you already made an account (y/n)? ")
    if (playerLoadString.upper() == "Y"):
        print("Welcome back!")
        sleep(1)
        loaded = lib.playerLoad(player)
        if loaded == True:
            print("Loading your account...")
            sleep(2)
            print(f"First of all, your account name: {player.name}.")
            sleep(1)
            print(f"Your achievement(s): {player.achievements}.")
            sleep(1)
            print(f"Here's how many LOCATION COINS you have: {player.LOCATION_COINS}.")
            sleep(1)
            print("")
            print("")
            print("Heres a quick random line for you:")
            sleep(1)
            spicerUpper = random.randint(1, 3)
            if spicerUpper == 1:
                print("So, have you been to any new places?")
            if spicerUpper == 2:
                print("Any reccomendations or bugs you've found? Email them to redstonedude1056@gmail.com")
            if spicerUpper == 3:
                print("If you find any parks that arent covered in this program in you zip code, then don't tell anyone.")
            sleep(2)
            print("Loading game...")
            sleep(3)
            playerLoadLoopBool = False
        elif loaded == False:
            playerLoadLoopBool = True

    elif (playerLoadString.upper() == "N"):
        player.name = str(input("Make your username: "))
        filename = f"assets/user/runtime/{player.name}.fblasave"

        if os.path.exists(filename):
            print("Sorry, that username is already taken. Try another one!")
        else:
            print("Okay, you'll start fresh then!")
            sleep(1)
            print("Loading game...")
            sleep(3)
            break

    else:
        print("Your reponse wasn't recognized. Enter Y for yes and N for no.")


#MAIN LOOP
print("")
print("")
print("")
print("")
print("")

zipCodeBool = False
while zipCodeBool == False:
    #zipcode interactable thingy
    zipcode = input("Enter your ZIP code: ")
    print("Loading...")
    print("")

    #source 1
    location = lib.getLocation(zipcode, lib.api_key)

    if location: #lil snippet from github
        latitude, longitude = location

        places = lib.get_places(latitude, longitude)

        for place in places["features"]:
            name = place["properties"].get("name")

            if name:
                parkNames.append(name)

    else:
        print("The ZIP code you entered is invalid.")


    if len(parkNames) < 10:
        print("Not enough parks found for this ZIP code.")
        sleep(1)
        print("Try again later.")
        sleep(2)
    else:
        randomPark = random.sample(parkNames, 10)
        zipCodeBool = True;

print("Done!")
sleep(1)
            

#new code goes here after snippet
print("Thank you for answering truthfully!")
sleep(1)
lib.locationCoinAdder(player, 5)
sleep(3)

receivedInput1 = lib.askDecision(randomPark[0])

if receivedInput1.upper() == "Y":
    print("That's Great!")
    sleep(1)
    lib.locationCoinAdder(player, 5)
elif receivedInput1.upper() == "N":
    print("Okay, that's still good.")
    sleep(0.7)
    print(f"Take it as a reccomendation! Next time you're bored, you could visit {randomPark[0]}.")
    sleep(2)

receivedInput2 = lib.askDecision(randomPark[1])

if receivedInput2.upper() == "Y":
    print("That's Great!")
    sleep(1)
    lib.locationCoinAdder(player, 5)
elif receivedInput2.upper() == "N":
    print("Okay, that's still good.")
    sleep(0.7)
    print(f"Take it as a reccomendation! Next time you're bored, you could visit {randomPark[1]}.")
    sleep(2)

receivedInput3 = lib.askDecision(randomPark[2])
    
if receivedInput3.upper() == "Y":
    print("That's Great!")
    sleep(1)
    lib.locationCoinAdder(player, 5)
elif receivedInput3.upper() == "N":
    print("Okay, that's still good.")
    sleep(0.7)
    print(f"Take it as a reccomendation! Next time you're bored, you could visit {randomPark[2]}.")
    sleep(2)

receivedInput4 = lib.askDecision(randomPark[3])
        
if receivedInput4.upper() == "Y":
    print("That's Great!")
    sleep(1)
    lib.locationCoinAdder(player, 5)
elif receivedInput4.upper() == "N":
    print("Okay, that's still good.")
    sleep(0.7)
    print(f"Take it as a reccomendation! Next time you're bored, you could visit {randomPark[3]}.")
    sleep(2)

receivedInput5 = lib.askDecision(randomPark[4])
            
if receivedInput5.upper() == "Y":
    print("That's Great!")
    sleep(1)
    lib.locationCoinAdder(player, 5)
elif receivedInput5.upper() == "N":
    print("Okay, that's still good.")
    sleep(0.7)
    print(f"Take it as a reccomendation! Next time you're bored, you could visit {randomPark[4]}.")
    sleep(2)

print("Based on your choices, our program has decided 5 parks you may want to visit.")
sleep(1)
print("DRUMROLL PLEASE......")
sleep(2)
print(f"And the parks are: {randomPark[5]}, {randomPark[6]}, {randomPark[7]}, {randomPark[8]}, {randomPark[9]}")
sleep(5)
print(f"Your Location Coin Score: {player.LOCATION_COINS}")

if "Exclusive Traveler" not in player.achievements:
    if player.LOCATION_COINS >= 25:
        print("Wow, it looks like you've been to a lot of places!")
        lib.achievmentAwarder(player, "Exclusive Traveler", "An award for going to a crazy amount of places!")
        sleep(1)

if "Pity" not in player.achievements:
    if player.LOCATION_COINS <= 5:
        lib.achievmentAwarder(player, "Pity", "An award for going to...      ...nowhere.")
        sleep(1)

lib.playerSave(player)
print("")
print("")
sleep(3)
print("And that's it, see you next double-click!")
sleep(2)
input("Press Enter to exit... ")

#AND MY BIBLIOGRAPY (because i keep stealing from websites :) )
#https://apidocs.geoapify.com/docs/geocoding                   SOURCE 1
#https://apidocs.geoapify.com/docs/places                      SOURCE 2
#https://requests.readthedocs.io/en/latest/user/quickstart     SOURCE 3