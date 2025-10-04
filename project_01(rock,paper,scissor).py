
import random
computer =  random.choice([-1,0,1])
n = input("Enter your choice:")
nd={"r": 1 ,"p":0 , "s":-1}
reverse_nd = {1:"rock", 0 : "paper" , -1 :"scissor"}

you = nd[n]
print(f"you chose {reverse_nd[you]}")
print(f"computer chose {reverse_nd[computer]}")
if (computer == you):
    print("its a draw")

else :
    if (computer == 1 and you == 0):
        print("you win!")
    elif(computer == 1 and you == -1):
        print("you lose!")
    elif (computer == 0 and you == -1):
        print("you win!")
    elif(computer == -1 and you == 1):
        print("you win!")
    elif(computer == -1 and you == 0):
        print("you lose!")
    elif(computer == 0 and you == 1):
        print("you lose!")
    else:
        print("something went wrong")