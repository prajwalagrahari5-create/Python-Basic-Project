questions = [
    ["Who is Ranveer Singh?", "Actor", "Doctor", "Cricketer", "Plumber", 1],
    ["Who is Virat Kohli?", "Actor", "Cricketer", "A good President", "Husband", 2],
    ["Who is Hardik Pandya?", "Cricketer", "A good Husband", "Husband", "All-rounder", 1]
]

prizes = [1000, 23000, 33333]
total = 0
i = 0

for question in questions:
    print(question[0])
    print(f"a. {question[1]}")
    print(f"b. {question[2]}")
    print(f"c. {question[3]}")
    print(f"d. {question[4]}")

    a = input("Enter your answer. 1 for a, 2 for b, 3 for c, 4 for d: ")

    if int(a) == question[5]:
        print("Correct Answer")
        total += prizes[i]
        print(f"You won {total}")
        i += 1
    else:
        print(f"Incorrect, The correct answer was {question[question[5]]}")
        print("Better luck next time")
        break


