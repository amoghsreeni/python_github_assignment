print("Welocome to my Python program!")
savings = input("How much money did you save today?")
savings = flot(savings)
weekly_savings = savings * 7
print(f"You are on track to save {weekly_savings} dollars this week.")
try:
    savings = float(savings)
except ValueError:
    print("Please enter a valid number.")
    exit()