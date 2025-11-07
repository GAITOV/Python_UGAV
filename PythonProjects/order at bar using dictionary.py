menu = {"popcorn": 5.9, "soda": 3.0, "candy": 4.0, "nachos": 6.0}
order = []
total = 0

print("Welcome to the Snack Bar! Here's our menu:")
print("------------- MENU -------------")
for item, price in menu.items():
    print(f"{item.capitalize():10}: ${price:.2f}")
print("--------------------------------")
print()

while True:
    choice = input("What would you like to order? (Type 'done' to finish): ").lower()
    if choice == "done":
        break
    elif choice in menu:
        order.append(choice)
    else:
        print("Sorry, we don't have that item. Please choose from the menu.")

for item in order:
    total += menu[item]
    print (f"1 x {str(item)}, {menu[item]:.2f}")
print(f"Your current total is: ${total:.2f}")
