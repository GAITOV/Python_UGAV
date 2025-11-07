while True:
    name = input("Enter your name? ")
    name1 = name.replace(" ", "")
    length_of_name = len(name1)

    if length_of_name > 12:
        print("Your name must contain no more than 12 characters!")
        continue
    if not name1.isalpha():
        print("Your name must contain only letters!")
        continue
    print(f"Hello, {name} welcome to the beginning of programming :)")
    break
