import random
r = random.randint(1,20)

print("Guess a number between 1 and 20 ")
while(True):
    inp = int(input())
    if(inp<r):
        print("Wrong guess, try a greater number")
    elif(inp>r):
        print("Wrong guess, Try a smaller number")
    else:
        print("Congratulation, You guessed correct number!!")
        break;