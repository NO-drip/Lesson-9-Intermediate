student = input("Do you have a medical cause. Enter yes or no.")
if student == "yes":
    print ("You are allowed to enter the exam.")
else:   
    attendance = int (input("What is your attendance?"))
    if attendance >= 75:
     print ("You are allowed to go.")
    else: print("You are not allowed to go.")

    