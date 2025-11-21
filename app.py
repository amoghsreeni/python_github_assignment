print("Welocome to my Python program!") #Prints introduction
savings = input("How much money did you save today?") #Asks user for input which is the amount of money they saved today
savings = float(savings) #Convert input to float
weekly_savings = savings * 7 #Calculates weekly savings
print(f"You are on track to save {weekly_savings} dollars this week.") #Prints savings for the week
try:  #simple handling error
    savings = float(savings)
except ValueError:
    print("Please enter a valid number.")
    exit()