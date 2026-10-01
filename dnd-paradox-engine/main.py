from scripts import menus
from scripts import save_manager
from scripts.creator import build_character
from scripts import game
import time

def engine_loop():
    while True:
        action = menus.display_main_menu()
        # Player creation and initial save
        if action == "new":
            while True:
                name = input("Please enter your character's name: ").strip().capitalize()
                if not name:
                    print("\n[!] Name cannot be blank. Please enter a name.")
                elif save_manager.save_exists(name):
                    print(f"\n[!] A save file named '{name}' already exists. Please pick another name.")
                else:
                    break
            player_data = save_manager.create_new_profile(name)
            player_data = build_character(player_data)
            while True:
                confirm = input("\n Are you ready to begin your journey? (Y/N):").capitalize()
                if confirm == "Y":        
                    save_manager.save_game(player_data)
                    print(f"Profile for {name} successfully created!")
                    # Game starts
                    player_data = game.prologue(player_data)
                    while True:
                        if player_data.get("game_over_action") == "menu": 
                            break
                        elif player_data.get("game_over_action") == "reload": 
                            player_data = save_manager.load_game(player_data["name"]) 
                            player_data["game_over_action"] = None
                        player_data = game.resume_game(player_data)
                        if player_data.get("game_over_action") != "reload":
                            break
                    break
                elif confirm == "N":
                    print("\nCharacter discarded. The time line fades", end="", flush=True)
                    for _ in range(3):
                        time.sleep(1)
                        print(".", end="", flush=True)
                    time.sleep(1)
                    break
                else:
                    print("\n[!] Please enter Y or N.")
                    time.sleep(1.75)
        # Load a save
        elif action == "load":
            available_saves = save_manager.get_available_saves()
            if not available_saves:
                print("No saves found")
                continue
            while True:
                time.sleep(0.5)
                menus.display_save_list(available_saves)
                user_input = input("Select your save (or type 'back'): ").strip().lower()
                if user_input == "back":
                    break
                selected_save = next(
                    (save for save in available_saves if save.strip().lower() == user_input), 
                    None
                )
                if selected_save:
                    player_data = save_manager.load_game(selected_save)
                    menus.display_character_profile(player_data)
                    time.sleep(1.25)
                    print("Loading save", end="", flush=True)
                    for _ in range(3):
                        time.sleep(1)
                        print(".", end="", flush=True)
                    time.sleep(1)
                    print("\n\n* You slowly open your eyes. The familiar warmth of Oakhaven welcomes you back... *\n")
                    time.sleep(2)
                    while True:
                        player_data = game.resume_game(player_data)
                        
                        if player_data.get("game_over_action") == "reload":
                            player_data = save_manager.load_game(player_data["name"])
                            player_data["game_over_action"] = None
                        else:
                            break
                    break
                else:
                    print("\n[!] Invalid save. Please select your save.")
                    time.sleep(1.25)
        # Exit game
        elif action == "exit":
            print("\nSo long adventurer, until next time!\n")
            break
        # Invalid option
        elif action == "invalid":
            pass


if __name__ == "__main__":
    engine_loop()