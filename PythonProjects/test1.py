#height = int(input("Enter height of the area: "))
#width = int(input("Enter width of the area: "))
#shape = input("Enter icon to use: ")

#for x in range(height):
    #for i in range(width):
        #print(shape, end= "")
    #print()
questions = [ "How many continents are there? ",
              "What is the capital of India? ",
              "what are the primary colors? ",
              "How many days are there in a year? "]
options = [ ["1. Four", "2. Nine", "3. Seven", "4. Eight"],
            ["1. Chennai", "2. Mumbai", "3. New Delhi", "4. Kolkata"],
            ["1. Red, Green and Yellow", "2. Red, Blue and Yellow", "3. Red, Blue and Green", "4. Blue, Yellow and Black"],
            ["1. 360", "2. 365", "3. 364", "4. 366"]]
solutions = [3, 3, 2, 2]
guesses = []
score = 0

for question in questions:
    print("-----------------------------------------")
    print(question)
    for option in options[questions.index(question)]:
        print(option)
    guess = int(input("Enter your answer (1-4): "))
    if guess == solutions[questions.index(question)]:
        print("Correct!")
        score += 1
    else:
        print(f"Wrong! the answer is {solutions[questions.index(question)]}")
    guesses.append(guess)
print("-----------------------------------------")
print(f"Your final score is {score} out of {len(questions)} or {int(score/len(questions)*100)}%")
print("-----------------------------------------")

print("Guesses: ", end=" ")
for guess in guesses:
    print(guess, end=" ")
print()
print("Answers: ", end=" ")
for solution in solutions:
    print(solution, end=" ")
print()
print("-----------------------------------------")
print("Thank you for playing!")
print("-----------------------------------------")