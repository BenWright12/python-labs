import time

# Main menu display
def display_main_menu():
    print("=" * 45)
    print("----- THE VANGUARD PARADOX -----".center(45, " "))
    print("=" * 45)
    print("[1] New Game   [2] Load Game   [3] Exit".center(45, " "))
    time.sleep(0.25)
    choice = input("\nSelect an option: ").strip().lower()
    print()

    if choice in ["1", "new game", "new", "n"]:
        return "new"
    elif choice in ["2", "load game", "load", "l"]:
        return "load"
    elif choice in ["3", "exit", "quit", "e", "q"]:
        return "exit"

    print("\n[!] Invalid choice. Please enter 1, 2, or 3.")
    time.sleep(2)
    print()
    return "invalid"

# Character profile display
def display_character_profile(player_data):
    stats = player_data['stats']
    
    print("\n" + "-"*45)
    print("               CHARACTER PROFILE")
    print("-"*45)
    print(f" Name:   {player_data['name']}")
    print(f" Day:    {player_data['day']}")
    print(f" Class:  {player_data['class']}")
    print(f" Health: {player_data['health']}")
    print(f" Weapon:  {player_data['weapon']} (+{player_data['equipped_damage']}) DMG")
    print(f" Armor:  {player_data['armor']} (+{player_data['equipped_defence']}) DEF")
    print(f" Stats:  STR [{stats['STR']}]  AGI [{stats['AGI']}]  INT [{stats['INT']}]  CHA [{stats['CHA']}]")
    print(f" Gold:   {player_data['gold']}g")
    print("-"*45 + "\n")

# Load display
def display_save_list(available_saves):
    print("-"*45)
    print(" Load Game ".center(45, " "))
    print("-"*45)
    for saves in available_saves:
        print(f"- {saves}")
        time.sleep(0.1)
    print("-"*45)
    print()

# Game over display
def display_game_over(reason="Your journey has come to an end.", player_data=None):
    print("\n" + "!" * 50)
    print(" GAME OVER ".center(50, "!"))
    print("!" * 50)

    if player_data:
        print(f"\n RIP {player_data.get('name', 'Adventurer')}")
        print(f" Survived until: Day {player_data.get('day', 1)}")
        print(f" Class: {player_data.get('class', 'Unknown')}")
        
    print(f"\n> {reason}\n")
    time.sleep(1.5)
    
    print("[1] Reload Last Save")
    print("[2] Return to Title Screen")
    while True:
        choice = input("\nSelect an option: ").strip()
        if choice == "1":
            return "reload"
        elif choice == "2":
            return "menu"
        else:
            print("[!] Invalid choice. Enter 1 or 2.")
