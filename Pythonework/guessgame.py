import random
jackpot = random.randint(1,100)

guess= int(input("Enter your guess number"))
counter = 1

while guess != jackpot:
    if guess < jackpot:
        print("Incorrect Guess Higher")
    else:
        print("Incorrect Guess Lower")
    
    guess = int(input("Enter Your Guess No"))
    counter += 1

print("right answer")
print("you took",counter,"attempts")