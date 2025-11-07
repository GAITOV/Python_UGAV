name = input("What is your name? ")
print("Hello, " + name + " welcome to the beginning of programming :)")

birth_year = input("What year were you born? ")
age = 2025 - int(birth_year)
print("So you must be " + str(age) + " years old!")
Magic = input(
    "I am a smart machine that can add numbers. Would you like me to demonstrate? ")
if (Magic == "yes" or Magic == "Yes" or Magic == "Y" or Magic == "y"):
    print("Great! I can add two numbers for you.")
    First_number = input("Enter your first number: ")
    Second_number = input("Enter your second number: ")
    User_sum = float(First_number) + float(Second_number)
    print("The sum of " + First_number + " and " +
          Second_number + " is " + str(round(User_sum)))

if (Magic == "no" or Magic == "No" or Magic == "N" or Magic == "n"):
    print("Oh, that's okay. Have a great day!")

Weight = input("What is your weight? ")
Conversion = input("(K)g or (L)bs: ")
if (Conversion.upper() == "K"):
    Converted_weight = float(Weight) * 2.20462
    print("Your weight in pounds is " + str(Converted_weight) + " lbs.")
if (Conversion.upper() == "L"):
    Converted_weight = float(Weight) / 2.20462
    print("Your weight in kilograms is " + str(Converted_weight) + " kgs.")
