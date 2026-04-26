from player import get_player_choice
from computer import get_computer_choice

playing = True

def start_game():
    global playing

    while playing:
        player = get_player_choice()
        computer = get_computer_choice()

        print(f"player: {player}")
        print(f"computer: {computer}")

        if player == computer:
            print("It's a tie!") 

        elif player == "stone" and computer == "scissors":
            print("You Win!")

        elif player == "paper" and computer == "stone":
            print("You Win!")

        elif player == "scissors" and computer == "paper":
            print("You Win!")

        else:
           print("You lose!")

        if input ("Play again? (y/n):").lower()!="y":
           playing = False
           print("Thanks for playing")
           start_game        