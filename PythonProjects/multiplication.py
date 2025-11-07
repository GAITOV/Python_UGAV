tabel = input("Enter a number to show its multiplication list: ")
while not tabel == "":
    maximum = int(tabel)*10
    for number in range(int(tabel),maximum+int(tabel), int(tabel)):
        print(number)
    tabel = input("Enter a number to show its multiplication list: ")


number_input = int(input("Enter a number: "))
while not number_input == "":
    multi_table = [x*number_input for x in range(1,11)]
    print(multi_table)
    number_input = int(input("Enter a number: "))