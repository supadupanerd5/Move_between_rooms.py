# Simplified Dragon Text Game
# This program allows the player to move between connected rooms
# or enter "exit" to end the game.

# A dictionary for the simplified dragon text game.
# The dictionary links a room to other rooms.
rooms = {
    "Great Hall": {"south": "Bedroom"},
    "Bedroom": {"north": "Great Hall", "east": "Cellar"},
    "Cellar": {"west": "Bedroom"}
}


def play_game():
    """Run the room-navigation game until the player chooses to exit."""
    current_room = "Great Hall"

    print("Welcome to the Simplified Dragon Text Game!")
    print("Move by entering 'go north', 'go south', 'go east', or 'go west'.")
    print("You can also enter a direction by itself, or type 'exit' to quit.")

    # Continue playing until the player enters the exit room.
    while current_room != "exit":
        print("\nYou are currently in the", current_room + ".")
        command = input("Enter your move: ").strip().lower()

        if command == "exit":
            current_room = "exit"
            print("Thanks for playing. Goodbye!")

        elif command.startswith("go "):
            direction = command[3:].strip()

            if direction in rooms[current_room]:
                current_room = rooms[current_room][direction]
                print("You move", direction + ".")
            else:
                print("You cannot go that way. Please choose a valid direction.")

        elif command in ("north", "south", "east", "west"):
            direction = command

            if direction in rooms[current_room]:
                current_room = rooms[current_room][direction]
                print("You move", direction + ".")
            else:
                print("You cannot go that way. Please choose a valid direction.")

        else:
            print("Invalid command. Enter 'go' followed by a direction, or type 'exit'.")


if __name__ == "__main__":
    play_game()
