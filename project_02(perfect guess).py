import random
r = random.randint(1,100)
a=-1
guesses = 1
while(a !=r):
    guesses +=1
    a=int(input("Guess a number:"))
    if (a>r):
        print("your guess is high lower number pls")
    else:
        print("your guess is low higher number pls")
print(f"you guessed the number in ",{guesses},"tries")
