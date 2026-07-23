questions =["Which of the following is not a vector quantity?",
            "Which gas is produced when zinc reacts with dilute hydrochloric acid?",
            "Which part of the eye controls the amount of light entering the eye?",
            "The SI unit of electrical resistance is:",
            "Which vitamin is mainly produced in the human body when the skin is exposed to sunlight?",
            "Which law states that the pressure of a fixed mass of gas is inversely proportional to its volume at constant temperature?",
            "Which of the following has the highest pH value?",
            "Which type of mirror is used in vehicle rear-view mirrors?",
            "Which of the following is not a renewable source of energy?",
            "Which of the following organisms can prepare its own food?"]

options=[
         ("A. Force","B. Velocity","C. Acceleration","D. Speed"),
         ("A. Oxygen","B. Hydrogen ","C. Carbon dioxide","D. Nitrogen"),
         ("A. Retina","B. Cornea","C. Iris","D. Optic nerve"),
         ("A. Volt","B. Ampere","C. Ohm","D. Watt"),
         ("A. Vitamin A","B. Vitamin B₁₂","C. Vitamin C","D. Vitamin D"),
         ("A. Charles's Law","B. Boyle's Law","C. Newton's Law","D. Ohm's Law"),
         ("A. Lemon juice","B. Distilled water","C. Vinegar","D. Sodium hydroxide solution"),
         ("A. Concave mirror","B. Convex mirror","C. Plane mirror","D. Cylindrical mirror"),
         ("A. Solar energy","B. Wind energy","C. Coal","D. Hydroelectric energy"),
         ("A. Mushroom","B. Human","C. Green plant","D. Amoeba"),
         ]
guesses=[]
answers=["D","B","C","C","D","B","D","B","C","C"]
score=0
questions_num = 0
guess=""

for question in questions:
    print()
    print(question)
    for option in options[questions_num]:
        print(option)

    while True:
        guess = input("ENTER (A,B,C,D):").upper()
        if guess in ["A", "B", "C", "D"]:
            break
        else:
            print("Invalid. you did not enter (A,B,C,D)")

    guesses.append(guess)

    if guess == answers[questions_num]:
        score += 1
        print("Correct!")
    else:
        print("Incorrect!")
        print(f"{answers[questions_num]} is the correct answer")

    questions_num += 1

print("---------------")
print("----RESULT-----")
print("---------------")
print("guesses:",end=" ")
for guess in guesses:
   print(guess,end=" ")
print()
print("answers:",end=" ")
for answer in answers:
     print(answer,end=" ")

print()
score=int((score/len(questions))*100)
print(f"Your score is : {score}%")
