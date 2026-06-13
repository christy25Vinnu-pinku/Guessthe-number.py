import random
secret_number=random.randint(1,20)
while True:
    guessed_number=int(input("Guess the number"))
    if secret_number==guessed_number:
        print("congrats yearrr!....you won the Game")
        break
    elif guessed_number<secret_number:
        print("sup! Its Too Short yearrr....Try again")
    else:
        print("sup! Its Too Large yearrr....Try again")