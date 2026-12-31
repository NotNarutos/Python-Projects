import random

CHOICES = ["rock", "paper", "scissors"]


def decide_winner(player, computer):
    if player == computer:
        return "tie"
    elif (player == "rock" and computer == "scissors") or \
         (player == "paper" and computer == "rock") or \
         (player == "scissors" and computer == "paper"):
        return "player"
    else:
        return "computer"


def main():
    player_score = 0
    computer_score = 0
    print("=== Rock Paper Scissors ===")

    while True:
        player = input("Choose rock, paper, scissors, or quit: ").strip().lower()
        if player == "quit":
            break
        if player not in CHOICES:
            print("Please enter rock, paper, or scissors.")
            continue

        computer = random.choice(CHOICES)
        print("Computer chose:", computer)
        winner = decide_winner(player, computer)

        if winner == "player":
            print("You win this round!")
            player_score += 1
        elif winner == "computer":
            print("Computer wins this round.")
            computer_score += 1
        else:
            print("It's a tie.")

        print("Score - You:", player_score, "Computer:", computer_score)

    print("Final score - You:", player_score, "Computer:", computer_score)
    print("Thanks for playing!")


if __name__ == "__main__":
    main()
