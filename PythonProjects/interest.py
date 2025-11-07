principle = 0
rate = 0
time = 0

while True:
    principle = float(input("Enter the principle amount: "))
    if principle <= 0:
        print("Principle amount must be greater than 0!")
    else:
        break
while True:
    rate = float(input("Enter the rate in %: "))
    if rate <= 0:
        print("Rate must be greater than 0!")   
    else:
        break 
while True:
    time = int(input("Enter the time in years: "))
    if time <= 0:
        print("Time must be greater than 0!")
    else:
        break
final_amount = principle * pow (1 + (rate/100), time)
print(f"The final amount after {time} years is: ${final_amount:,.2f}")