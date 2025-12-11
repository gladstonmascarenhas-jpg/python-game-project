import random
'''
1 = for snake
-1 = for water
0 = for gun
'''

computer = random.choice([1, -1, 0])

youstr = input("enter your choice (s for snake , w for water g for gun): ")

youDict = {"s":1, "w":-1, "g":0}
reverseDict = {1: "snake", -1: "water", 0:"gun"}

you = youDict[youstr]

print(f"your choice {reverseDict[you]}\n computer choice {reverseDict[computer]} ")
if (computer == you):
    print("Draw match")
elif (computer == you)== 0 or (computer == you)==-1:
    print("you lose")
else:
    print("you win")
