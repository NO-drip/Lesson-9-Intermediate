ride = input("Please choose your ride. Bike or Car?")
if ride == "Bike":
    type = input("Which bike would you like? Dirt bike or BMX?")
    if type == "Dirt bike":
        print("Nice choice. You rock!")
    if type == "BMX":
        print ("Mountain climber. Love it.")
elif ride == "Car":
    type_1 = input("What type of car? Sports car or SUV?")
    if type_1 == "Sports car":
        print("You love a sporty drive. Don't you!")
    if type_1 == "SUV":
        print ("A fan of big cars eh!")
else: print ("Sorry, wrong choice!")
    

