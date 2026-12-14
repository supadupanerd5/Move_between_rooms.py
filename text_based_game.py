"""The Lost Treasure of Shadow Castle: a command-line text adventure."""
# Name: [Laurence Starks]


def show_instructions():
    """Display the goal and commands for the game."""
    print("The Lost Treasure of Shadow Castle")
    print("Collect all 7 items to win. Avoid the Shadow King in the Dungeon!")
    print("Move by entering: go north, go south, go east, or go west")
    print("Pick up an item by entering: get item name")
    print("Enter 'quit' to end the game.\n")


def show_status(current_room, inventory, rooms):
    """Display the player's room, inventory, exits, and room item."""
    print("\n------------------------------")
    print(f"You are in the {current_room}.")

    if inventory:
        print("Inventory:", ", ".join(inventory))
    else:
        print("Inventory: empty")

    room_data = rooms[current_room]
    item = room_data.get("item")
    if item:
        print(f"You see the {item}.")
    elif room_data.get("villain"):
        print("The Shadow King is here!")
    else:
        print("There are no items in this room.")

    exits = [direction for direction in ("north", "south", "east", "west")
             if direction in room_data]
    if exits:
        print("Available directions:", ", ".join(exits))
    print("------------------------------")


def main():
    """Run the game until the player wins, loses, or quits."""
    rooms = {
        "Grand Hall": {
            "north": "Armory",
            "west": "Library",
            "east": "Alchemy Lab",
            "south": "Dungeon",
        },
        "Observatory": {
            "east": "Armory",
            "item": "Star Chart",
        },
        "Armory": {
            "west": "Observatory",
            "east": "Clock Tower",
            "south": "Grand Hall",
            "item": "Silver Key",
        },
        "Clock Tower": {
            "west": "Armory",
            "south": "Alchemy Lab",
            "item": "Ancient Gear",
        },
        "Library": {
            "east": "Grand Hall",
            "south": "Greenhouse",
            "item": "Ancient Map",
        },
        "Alchemy Lab": {
            "west": "Grand Hall",
            "north": "Clock Tower",
            "south": "Treasure Vault",
            "item": "Healing Potion",
        },
        "Greenhouse": {
            "north": "Library",
            "item": "Moonflower",
        },
        "Treasure Vault": {
            "north": "Alchemy Lab",
            "item": "Crystal",
        },
        "Dungeon": {
            "north": "Grand Hall",
            "villain": "Shadow King",
        },
    }

    current_room = "Grand Hall"
    inventory = []
    total_items = 7

    show_instructions()

    while True:
        show_status(current_room, inventory, rooms)
        command = input("What would you like to do? ").strip().lower()

        if command == "quit":
            print("Thanks for playing!")
            break

        if command.startswith("go "):
            direction = command[3:].strip()
            if direction in rooms[current_room]:
                current_room = rooms[current_room][direction]
                if rooms[current_room].get("villain"):
                    print("\nThe Shadow King catches you. Game over!")
                    break
            else:
                print("You can't go that way. Choose one of the available directions.")

        elif command.startswith("get "):
            requested_item = command[4:].strip()
            room_item = rooms[current_room].get("item")

            if room_item and requested_item == room_item.lower():
                inventory.append(room_item)
                del rooms[current_room]["item"]
                print(f"You picked up the {room_item}.")
                if len(inventory) == total_items:
                    print("\nYou collected all 7 items and uncovered the Lost Treasure!")
                    print("You win!")
                    break
            elif room_item:
                print(f"That item is not here. Try: get {room_item.lower()}")
            else:
                print("There is no item here to collect.")

        else:
            print("Invalid command. Use 'go direction', 'get item name', or 'quit'.")


if __name__ == "__main__":
    main()
