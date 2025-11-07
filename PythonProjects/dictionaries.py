capitals = {"France": "Paris", 
            "Germany": "Berlin", 
            "Italy": "Rome",
            "Denmark": "Copenhagen","Spain": "Madrid","Portugal": "Lisbon","Greece": "Athens","Netherlands": "Amsterdam","Belgium": "Brussels"}
request = input("Enter the name of a country: ")
if request in capitals:
    print(f"The capital of {request} is {capitals[request]}")
else:
    print(f"Sorry, I don't have the capital of {request}")
    print("Would you like to add it to the dictionary?")
    if input("Enter Y for yes or N for no: ").upper() == "Y":
        New_country = request
        New_capital = input(f"Enter the capital of {New_country}: ")
        capitals.update({New_country: New_capital})
        print("The new country and capital have been added to the dictionary.")
        print(capitals)
        print("Do you wish to undo this change?")
        print("Enter Y for yes or N for no: ")
        if input().upper() == "Y":
            capitals.pop(New_country)
            print("The change has been undone.")
            print(capitals)
        else:
            print("The change has been kept.")
    else: 
        print("No changes made to the dictionary.")
for key, value in capitals.items():
    print(f"{key}, {value}")