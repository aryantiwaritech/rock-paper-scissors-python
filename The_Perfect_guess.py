import random
n = random.randint(1,100)
a = -1
guess = 0
while (a!=n):
    guess +=1
    a = int(input("Guess a number: "))
    if (a>n):
        print("LOWER NUMBER PLEASE")
    else:
        print("HIGHER NUMBER PLEASE")
print(f"You guessed a correct number {n} in {guess} attempts")