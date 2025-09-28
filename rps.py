import random
choice = ['rock', 'paper', 'scissors']

print("Welcome to Rock, Paper, Scissors!")

while True:
    players_choice = input("Choose your move! Rock, Paper, Scissors: ").lower()
    computers_choice = random.choice(choice)
    print(f"The computer chose {computers_choice}\n")
    if players_choice == computers_choice:
        print("It is a tie!")
    elif (players_choice == "rock" and computers_choice == "scissors") or (players_choice == "scissors" and computers_choice == "paper") or (players_choice == "paper" and computers_choice == "rock"):
        print("YOU WIN!!!")
    else:
        print("Oooo, sorry you are a loser.")
    play_again = input("Do you want to play again? (y/n): ").lower()
    if play_again == "y":
        continue
    else:
        print("Thank you for playing!")
        break
