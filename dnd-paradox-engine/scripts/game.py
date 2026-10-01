import time
import random
from scripts import prologues
from scripts import story
from scripts import mechanics
from scripts import entities
from scripts import missions
from scripts import vendors
from scripts import save_manager

# Resume gameplay - location finder
def resume_game(player_data, is_loop=False):
    while True:
        if player_data is None:
            break
        if is_loop:
            print("\n" + "~" * 50)
            print(f"* You awaken with a gasp, {player_data.get('name', 'Adventurer')}. *")
            print("* The Chronos Core is cold against your chest. *")
            print(f"* The calendar beside you reads: Day {player_data.get('day', 1)}. *")
            print("~" * 50 + "\n")
            time.sleep(2)
            is_loop = False
            
        # If there's no location saved, default location is Oakhaven
        current_location = player_data.get("location", "Oakhaven")
        
        # Mapping the location strings to the actual functions
        location_map = {
            "Oakhaven": town_square,
            "Adventurer's Guild": adventurers_guild,
            "The Hollow Oak": vendors.the_hollow_oak,
            "The Iron Hearth": vendors.the_iron_hearth,
            "The Yew & String": vendors.the_yew_and_string,
            "The Whispering Jar": vendors.the_whispering_jar,
            "The Second Skin": vendors.the_second_skin
        }
        
        destination_function = location_map.get(current_location)
        if destination_function:
            player_data = destination_function(player_data)
        else:
            print(f"[!] ERROR: Unknown location '{current_location}'. Defaulting to Oakhaven.")
            player_data["location"] = "Oakhaven"
            player_data = town_square(player_data)
        if player_data and player_data.get("game_over_action") == "reload":
            player_data = save_manager.load_game(player_data["name"])
            player_data["game_over_action"] = None
            is_loop = True
            continue
        elif player_data and player_data.get("return_to_menu"):
            player_data["return_to_menu"] = False
            break
        continue
    return player_data

# Class prologue
def prologue(player_data):
    player_class = player_data.get("class", "").lower()
    if player_class == "warrior":
        player_data = prologues.warrior(player_data)
    elif player_class == "rogue":
        player_data = prologues.rogue(player_data)
    elif player_class == "mage":
        player_data = prologues.mage(player_data)
    elif player_class == "paladin":
        player_data = prologues.paladin(player_data)
    elif player_class == "ranger":
        player_data = prologues.ranger(player_data)
    elif player_class == "mercenary":
        player_data = prologues.mercenary(player_data)
    elif player_class == "wretch":
        player_data = prologues.wretch(player_data)
    else:
        print("[!] Unknown class. Sending directly to Oakhaven.")
    return player_data

# Starting point - the town square 
def town_square(player_data):
    while True: 
        # Dungeon break finale
        if player_data["day"] >= 14 and not player_data.get("game_cleared"): 
            # Trigger the finale sequence
            finale_result = story.dungeon_break_event(player_data)
            if finale_result == "loop":
                print("\n* The timeline unravels. You find yourself back where you last rested... *")
                time.sleep(3)
                player_data["game_over_action"] = "reload"
                return player_data
            elif finale_result == "menu":
                print("\nReturning to Main Menu...")
                player_data["return_to_menu"] = True
                time.sleep(2)
                return player_data

        # Options
        while True:
            if player_data.get("return_to_menu") or player_data.get("game_over_action"):
                return player_data
            hp = player_data["health"]
            max_hp = player_data["max_health"]
            gold = player_data["gold"]
            day = player_data["day"]
            # UI header
            print("\n" + "=" * 50)
            print("TOWN SQUARE OF OAKHAVEN".center(50))
            print(f"HP: {hp}/{max_hp}  |  Gold: {gold}g  |  Day: {day} of 14".center(50))
            print("=" * 50)
            # Oakhaven options
            print("\n" + "     " + " SERVICES ".center(40, "-"))
            print("  [1] Adventurer's Guild   - Contracts & Intro")
            print("  [2] The Hollow Oak       - Rest, Gear & Journal")

            print("\n" + "     " + " MERCHANTS ".center(40, "-"))
            print("  [3] The Iron Hearth       - Melee Weapons & Armor")
            print("  [4] The Yew & String     - Bows & Ranged Gear")
            print("  [5] The Whispering Jar   - Magic & Spells")
            print("  [6] The Second Skin      - Clothing & Accessories")

            print("\n" + "     " + " SYSTEM ".center(40, "-"))
            print("  [7] Retire               - Main Menu\n")

            choice_str = input("\nEnter your choice: ").strip()

            if choice_str.isdigit():
                choice = int(choice_str)
                
                if choice == 1:
                    adventurers_guild(player_data)
                elif choice == 2:
                    vendors.the_hollow_oak(player_data)
                elif choice == 3:
                    vendors.the_iron_hearth(player_data)
                elif choice == 4:
                    vendors.the_yew_and_string(player_data)
                elif choice == 5:
                    vendors.the_whispering_jar(player_data)
                elif choice == 6:
                    vendors.the_second_skin(player_data)
                elif choice == 7:
                    print("\nYou return to the title screen", end="", flush=True)
                    for _ in range(3):
                        time.sleep(1)
                        print(".", end="", flush=True)
                    print()
                    player_data["return_to_menu"] = True
                    return player_data
                    
                else:
                    print("[!] Invalid choice. Please select 1, 2, 3, 4, or 5.")
            else:
                print("\n[!] Please type a number (e.g., 1, 2).")

# Adventurer's Guild - introduction and mission finder location
def adventurers_guild(player_data):
    # Adding in time loop intro to start the main game function
    story.time_loop_intro(player_data)
    player_data["location"] = "Adventurer's Guild"
    print("\n" + "/\\" * 25)
    print(" THE ADVENTURER'S GUILD ".center(50, "="))
    print("\\/" * 25)
    time.sleep(0.5)
    guild_introduction = [
            "\nThe heavy oak doors shut behind you, muffling the town.",
            "Inside, the air is thick with pipe smoke and spilled ale.",
            "Mercenaries boast over tankards, while a stern looking",
            "desk lady organises stacks of parchment behind a long counter.",
            "Against the far wall stands the massive Dispatch Board",
            "with large, torn, stained paper pinned up by dagger tips.",
            "Some saying 'Adventurers Needed to Escort my Transport' while others",
            "seem calmer and are clearly aimed at rookies like 'Herbs Needed!'\n"
        ]
    for line in guild_introduction:
        print(line)
        time.sleep(0.1)
    time.sleep(7)

    # Options
    while True:
        if player_data.get("return_to_menu") or player_data.get("game_over_action"):
            return player_data
        
        print("[1] Talk to the Receptionist")
        print("[2] Check the Dispatch Board")
        print("[3] Return to Oakhaven")

        choice_str = input("\nEnter your choice: ").strip()
        if choice_str.isdigit():
            choice = int(choice_str)
            if choice == 1:
                if player_data["story_flags"].get("met_receptionist") == True:
                    print("\nMaria: \"Welcome back! You know the drill, check the board.\"")
                    time.sleep(1.5)
                else:
                    # Maria - Mechanics tutorial
                    guild_introduction = [
                    "\nDesk Lady: \"New blood, huh? Listen up. I'll only say this once.\"",
                    "Desk Lady: \"My name is Maria, You will always see me here. I'm here to keep an eye on punks like you in case you go causing any trouble.\"",
                    "Maria: \"Now, with introductions out the way. Let me give you a run down on how things work in this well... fine establishment and the surroundings.\"",
                    "Maria: \"That Dispatch Board over there has jobs. You take one, it'll cost you a full day of time.\"",
                    "Maria: \"Succeed, you get paid in Gold (g). Fail, and you might not come back in one piece.\"",
                    "Maria: \"Some of the big jobs require a crew. Don't be a hero team up if you have to. Your choices out there reflect on this Guild and obviously what others think of you.\"",
                    "Maria: \"Once you earn some coin, go spend it with the shopkeepers in Oakhaven. You won't survive out there looking like a peasant.\"",
                    "Maria: \"Need heavy iron or solid plate? Godwin runs the local forge. Prefer sticking to the shadows in light leather? Go see Perry down the lane.\"",
                    "Maria: \"If you shoot from a distance, Thorne handles the ranged gear. And if you happen to wield magic... trek across town to Elara the Seer.\"",
                    "Maria: \"Now stop leaning on my counter and pick a contract. Try not to get killed on your first day.\"",
                    ]
                    for index, line in enumerate(guild_introduction):
                            print(line)
                            time.sleep(0.1 if index < 3 else 0.2)
                    print()
                    time.sleep(5)
                    # story_flags update - first time meeting Maria
                    player_data["story_flags"]["met_receptionist"] = True
            elif choice == 2:
                # Dispatch board
                dispatch_board(player_data)
                if player_data.get("location") == "Oakhaven":
                    return player_data
            elif choice == 3:
                # Return to Oakhaven
                print("You step back out into the town square...")
                player_data["location"] = "Oakhaven"
                break
            else:
                print("[!] Invalid choice. Please select 1, 2 or 3.")
        else:
            print("\n[!] Please type a number (e.g., 1, 2, 3).")

def dispatch_board(player_data):
    player_data.setdefault("completed_missions", [])
    
    print("\n" + "="*50)
    print(" THE DISPATCH BOARD ".center(50, "="))
    print("="*50)
    print("\nYou inspect the active contracts pinned to the board...\n")
    time.sleep(1)
    
    while True:
        available = [m for m in missions.all_missions if player_data["day"] >= m["req_day"] and m["id"] not in player_data["completed_missions"]]
        
        print("-" * 30)
        print(f" DAY {player_data['day']} - ACTIVE CONTRACTS ".center(30, "-"))
        print("-" * 30)
        
        if not available:
            print("The board is empty. Rest at the Inn to advance the day.")
            input("\nPress Enter to leave the board...")
            break
        else:
            for i, mission in enumerate(available, 1):
                print(f"[{i}] {mission['title']}")
                
        print(f"\n[{len(available) + 1}] Leave the board")
        
        choice_str = input("\nEnter your choice: ").strip()
        if choice_str.isdigit():
            choice = int(choice_str)
            
            if choice == len(available) + 1:
                break
            elif 1 <= choice <= len(available):
                selected = available[choice - 1]
                print(f"\n" + "="*40)
                print(f" CONTRACT: {selected['title'].upper()} ".center(40, "="))
                print("="*40)
                time.sleep(1.5)
                mission_failed = False

                for stage in selected["stages"]:
                    # Healing item check
                    healing_items = [
                        item for item in player_data.get("inventory", []) 
                        if ("Potion" in item or "Salve" in item)
                    ]
                    max_hp = player_data.get("max_health", 100)

                    if healing_items and player_data["health"] < max_hp:
                        print(f"\n[!] Current Health: {player_data['health']}/{max_hp}. Healing items: {', '.join(healing_items)}")
                        use_potion = input("Would you like to use a healing item before this stage? (y/n): ").strip().lower()
                        
                        if use_potion == 'y':
                            item_to_use = healing_items[0]
                            player_data["inventory"].remove(item_to_use)
                            if "Greater" in item_to_use:
                                heal_amount = 25
                            elif "Potent" in item_to_use:
                                heal_amount = 20
                            else:
                                heal_amount = 15  
                                
                            player_data["health"] = min(max_hp, player_data["health"] + heal_amount)
                            print(f"[HEAL] You used {item_to_use} and restored {heal_amount} health! (Current HP: {player_data['health']}/{max_hp})")
                            time.sleep(1.5)

                    print(f"\n{stage['text']}")
                    time.sleep(2.5)

                    # Narrative stage
                    if stage["type"] == "narrative":
                        input("\nPress Enter to continue...")
                        continue
                    # Skill stage
                    elif stage["type"] == "skill":
                        stat_mod = mechanics.get_modifier(player_data["stats"][stage["stat"]])
                        skill_name = stage['stat'].upper()
                        target_dc = stage['dc']
                        print(f"\nRolling {skill_name} check... (Target: {target_dc})")
                        time.sleep(1.5) 
                        roll = random.randint(1, 20)
                        total = roll + stat_mod
                        
                        print(f"[DICE ROLL] You rolled a {roll} + {stat_mod} ({skill_name} Mod) = {total}!")
                        time.sleep(2)
                        
                        if total >= stage["dc"]:
                            print(f"\n[SUCCESS] {stage['pass_text']}")
                            if stage.get("stage_loot"):
                                print(f"[+] Loot Recovered: {stage['stage_loot']}")
                                player_data["inventory"].append(stage["stage_loot"])
                                time.sleep(2)
                        else:
                            print(f"\n[FAILED] {stage['fail_text']}")
                            time.sleep(2)
                            # Handle damage if failed
                            if stage.get("fail_dmg", 0) > 0:
                                actual_dmg = stage.get("fail_dmg", 0) - player_data.get("equipped_defence", 0)
                                if actual_dmg < 1: 
                                    actual_dmg = 1
                                print(f"Your armour absorbed some impact, but you take {actual_dmg} damage.")
                                player_data["health"] -= actual_dmg
                                time.sleep(1.5)
                                if player_data["health"] <= 0:
                                    death_action = mechanics.check_player_death(player_data, "You have succumbed to your injuries. Your contract ends in tragedy.")
                                    if death_action == "reload":
                                        print("\n* The timeline unravels. You find yourself back where you last rested... *")
                                        time.sleep(2)
                                        player_data["game_over_action"] = "reload"
                                        return player_data
                                    elif death_action == "menu":
                                        player_data["return_to_menu"] = True
                                        return player_data
                                    
                            # Check if failing this stage ruins the whole mission
                            if stage.get("fatal_fail", False):
                                print("\n[!] You are forced to abandon the contract. Mission Failed.")
                                time.sleep(2.5)
                                mission_failed = True
                                break
                    # Combat stage
                    elif stage["type"] == "combat":
                        print("\n[!] An enemy approaches! Prepare for combat.")
                        time.sleep(1.5)
                        
                        enemy_data = entities.board_enemies[stage["enemy_key"]]
                        player_data = mechanics.start_combat(player_data, enemy_data)
                        time.sleep(1)

                        if player_data.get("fled"):
                            print("\n[!] You fled the battle. The contract must be abandoned.")
                            player_data["fled"] = False 
                            mission_failed = True
                            time.sleep(2)
                            break
                        elif player_data["health"] > 0:
                            print(f"\n[VICTORY] {stage['pass_text']}")
                            time.sleep(2)
                        else:
                            death_action = mechanics.check_player_death(player_data, "You were slain in battle!")
                            if death_action == "reload":
                                print("\n* The timeline unravels. You find yourself back where you last rested... *")
                                time.sleep(2)
                                player_data["game_over_action"] = "reload"
                                return player_data
                            elif death_action == "menu":
                                player_data["return_to_menu"] = True
                                return player_data
                            
                # Mission completion block
                if not mission_failed and player_data["health"] > 0:
                    print("\n" + "="*40)
                    print(" CONTRACT COMPLETE ".center(40, "="))
                    print("="*40)
                    time.sleep(1)
                    print(f"Reward: {selected['reward_gold']}g")
                    player_data["gold"] += selected["reward_gold"]
                    time.sleep(1)
                    
                    if selected.get("loot"):
                        print(f"Loot Acquired: {selected['loot']}!")
                        player_data["inventory"].append(selected["loot"])
                    player_data["completed_missions"].append(selected["id"])
                    time.sleep(2.5)
                    
                if player_data["health"] > 0:
                    player_data["day"] += 1
                    print("\n[+] Exhausted, you return to town. A full day passes...")
                    time.sleep(3)
                    player_data["location"] = "Oakhaven"
                    return player_data
            else:
                print("\n[!] Invalid selection.")
                time.sleep(1)
        else:
            print("\n[!] Please type a number.")
            time.sleep(1)
    return player_data