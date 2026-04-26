options = ("stone","paper","scissors")

def get_player_choice():
    player = None
    while player not in options:
        player = input("Enter a choice (stone,paper,scissors):").lower()
        return player
    else:
        print("Invalid choice,try again!")