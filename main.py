import random

x = random.randint(-100, 100)
y = random.randint(-4000, 4000)
sol = random.randint(-8000, 8000)
oper = (random.choice(['+', '-']))

if y < 0:
    if oper == "-":
        oper = "+"
        y = abs(y)
if x == 0:
    while x == 0:
        x = random.randint(-100, 100)

user_number = int(input(f"Реши уравнение: {x}x {oper} {y} = {sol}:\n"))

if oper == "+":
    solution = (sol - y) / x
if oper == "-":
    solution = (sol + y) / x

solution = int(solution)

if user_number == solution:
    print("Correct!")
else:
    print(f"Wrong! The correct answer is {solution}.")