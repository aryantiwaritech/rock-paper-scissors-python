# rock paper scissor

"""1 = rock
2 = paper 
3 = scissor"""

import random
computer = random.choice([1,2,3])
youdict = {"Rock": 1, "Paper": 2, "Scissor": 3}
younum = input("Enter your choice(Rock , Paper , Scissor): ")
younum = younum.capitalize()
you = youdict[younum]
dict = {1: "Rock", 2: "Paper", 3: "Scissor"}

print("your choice =", younum)
print("computer choice =", dict[computer])

if computer == 1 and you ==2:
    print("You Win")
elif computer == 1 and you == 3:
    print("Computer Win")
elif computer == 2 and you == 1:
    print("Computer Win")
elif computer == 2 and you == 3:
    print("You Win")
elif computer == 3 and you == 1:
    print("You Win")
elif computer == 3 and you == 2:
    print("Computer Win")
elif computer == you:
    print("Draw")
else:
    print("something went wrong")