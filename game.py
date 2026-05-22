import random

choices = ["rock", "paper", "scissors"]

user_score = 0
computer_score = 0
rounds = 0

print("Rock Paper Scissors - Best of 5")

while rounds < 5:
    user = input("rock, paper, or scissors: ").strip().lower()

    if user not in choices:
        print("invalid input")
        continue

    computer = random.choice(choices)
    print("computer:", computer)

    if user == computer:
        print("tie")

    elif (user == "rock" and computer == "scissors") or \
         (user == "paper" and computer == "rock") or \
         (user == "scissors" and computer == "paper"):
        print("you win")
        user_score += 1

    else:
        print("computer wins")
        computer_score += 1

    rounds += 1
    print("score:", user_score, "-", computer_score)

print("\nFinal result:")

if user_score > computer_score:
    print("you won the game")
elif computer_score > user_score:
    print("you lost the game")
else:
    print("draw")
