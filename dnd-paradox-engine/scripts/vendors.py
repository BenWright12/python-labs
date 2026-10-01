import time
from scripts import items
from scripts import save_manager

# Selling function
def _handle_selling(player_data, vendor_type, vendor_name):
    inventory = player_data.setdefault("inventory", [])
    sellable = []

    # Base items that cannot be sold
    default_equipment = ("Fists", "Unarmed", "Rags", "None", "Clothes")

    # Checking equipped weapon
    curr_weapon = player_data.get("weapon")
    if curr_weapon and curr_weapon not in  default_equipment:
        for item in items.all_items:
            if item["name"] == curr_weapon and item.get("vendor_type") == vendor_type:
                sellable.append({"item": item, "source": "weapon"})
                break

    # Checking equipped armor
    curr_armor = player_data.get("armor")
    if curr_armor and curr_armor not in  default_equipment:
        for item in items.all_items:
            if item["name"] == curr_armor and item.get("vendor_type") == vendor_type:
                sellable.append({"item": item, "source": "armor"})
                break

    # Checking inventory
    for inv_name in inventory:
        for item in items.all_items:
            if item["name"] == inv_name and item.get("vendor_type") == vendor_type:
                sellable.append({"item": item, "source": "inventory"})
                break
    if not sellable:
        print(f"\n[!] You have no items that {vendor_name} is interested in buying.")
        return player_data

    # Displaying sell choices
    print("\n" + " SELLABLE ITEMS ".center(50, "-"))
    for idx, entry in enumerate(sellable, 1):
        s_item = entry["item"]
        sell_val = max(1, s_item["cost"] // 2)
        # Tagging equipped gear so the player knows what they are selling
        tag = ""
        if entry["source"] == "weapon":
            tag = " [Equipped Weapon]"
        elif entry["source"] == "armor":
            tag = " [Equipped Armor]"
        print(f"[{idx}] {s_item['name']}{tag} (Sell value: {sell_val}g)")
    print(f"[{len(sellable) + 1}] Cancel")

    sell_choice = input("\nSelect an item to sell: ").strip()
    if sell_choice.isdigit():
        s_idx = int(sell_choice) - 1
        if 0 <= s_idx < len(sellable):
            target = sellable[s_idx]
            item_to_sell = target["item"]
            sell_val = max(1, item_to_sell["cost"] // 2)

            # Gold received
            player_data["gold"] += sell_val

            # Removing item or reset slot to default
            if target["source"] == "inventory":
                player_data["inventory"].remove(item_to_sell["name"])
            elif target["source"] == "weapon":
                player_data["weapon"] = "Fists"
                player_data["equipped_damage"] = 0
                print(f"\n[-] You unequipped {item_to_sell['name']}. Weapon set to Fists.")
            elif target["source"] == "armor":
                player_data["armor"] = "Rags"
                player_data["equipped_defence"] = 0
                print(f"\n[-] You unequipped {item_to_sell['name']}. Armor set to Rags.")
            print(f"[+] Sold {item_to_sell['name']} to {vendor_name} for {sell_val}g!")
    return player_data

# Running shops
def run_merchant_shop(player_data, config):
    player_data.setdefault("bought_items", [])
    player_data.setdefault("inventory", [])
    player_data.setdefault("story_flags", {})

    print("\n" + "=" * 50)
    print(f" {config['shop_name'].upper()} ".center(50, "="))
    print("=" * 50)
    # Narrative dialogue setup
    flag = config.get("story_flag")
    if flag and player_data["story_flags"].get(flag):
        print(config["returning_intro"])
    else:
        print(config["initial_intro"])
        if flag:
            player_data["story_flags"][flag] = True
    time.sleep(1.5)
    while True:
        # Displaying equipment & gold status
        print("\n" + " CURRENT EQUIPMENT ".center(50, "-"))
        print(f"Current weapon: {player_data['weapon']} | {player_data['equipped_damage']} DMG")
        print(f"Current armor: {player_data['armor']} | {player_data['equipped_defence']} DEF")
        print(f"Current gold: {player_data['gold']}g")
        print("-" * 50)
        time.sleep(1)
        current_day = player_data["day"]

        # Gathering available stock for the current day
        available_weapons = []
        available_armour = []
        available_consumables = []

        for item in config["inventory"]:
            if current_day >= item.get("req_day", 1) and (item["name"] not in player_data["bought_items"] or item.get("heal", 0) > 0):
                if item.get("damage", 0) > 0:
                    available_weapons.append(item)
                elif item.get("defence", 0) > 0:
                    available_armour.append(item)
                elif item.get("heal", 0) > 0:
                    available_consumables.append(item)
        available_items = available_weapons + available_armour + available_consumables
        # Rendering vendor menu
        print("\n" + "=" * 50)
        print(f" {config['vendor_name']}'s Wares ".center(50, " "))
        print("=" * 50 + "\n")

        menu_num = 1
        if available_weapons:
            print(" WEAPONS ".center(50, "-"))
            for item in available_weapons:
                print(f"[{menu_num}] {item['name']} (Costs: {item['cost']}g | +{item['damage']} DMG)")
                print(f"    - {item['desc']}")
                menu_num += 1
            print("-" * 50)

        if available_armour:
            print("\n" + " ARMOUR ".center(50, "-"))
            for item in available_armour:
                print(f"[{menu_num}] {item['name']} (Costs: {item['cost']}g | +{item['defence']} DEF)")
                print(f"    - {item['desc']}")
                menu_num += 1
            print("-" * 50)

        if available_consumables:
                    print("\n" + " CONSUMABLES ".center(50, "-"))
                    for item in available_consumables:
                        print(f"[{menu_num}] {item['name']} (Costs: {item['cost']}g | Restores {item['heal']} HP)")
                        menu_num += 1
                    print("-" * 50)
        sell_choice = menu_num
        exit_choice = menu_num + 1
        print(f"\n[{sell_choice}] Sell items from inventory")
        print(f"[{exit_choice}] {config['exit_label']}")
        # Menu input handling
        choice_str = input("\nEnter your choice: ").strip()

        if not choice_str.isdigit():
            print("\n[!] Please type a number.")
            continue
        choice = int(choice_str)

        # Buying item
        if 1 <= choice <= len(available_items):
            selected_item = available_items[choice - 1]
            if player_data["gold"] >= selected_item["cost"]:
                player_data["gold"] -= selected_item["cost"]
                player_data["bought_items"].append(selected_item["name"])
                choice_2 = input(f"Do you want to equip {selected_item['name']}? (Y/N): ").strip().upper()

                if choice_2 == "Y":
                    if selected_item.get("damage", 0) > 0:
                        if player_data['weapon'] not in ["Fists", "None", "Rags"]:
                            print(f"{player_data['weapon']} stored in inventory.")
                            player_data["inventory"].append(player_data["weapon"])
                        player_data["weapon"] = selected_item["name"]
                        player_data["equipped_damage"] = selected_item["damage"]
                        print(f"{player_data['weapon']} equipped.")
                        
                    elif selected_item.get("defence", 0) > 0:
                        if player_data['armor'] not in ["Fists", "None", "Rags", "Clothes"]:
                            print(f"{player_data['armor']} stored in inventory.")
                            player_data["inventory"].append(player_data["armor"])
                        player_data["armor"] = selected_item["name"]
                        player_data["equipped_defence"] = selected_item["defence"]
                        print(f"{player_data['armor']} equipped.")
                    else:
                        print(f"[!] {selected_item['name']} stored in inventory.")
                        player_data["inventory"].append(selected_item["name"])
                else:
                    print(f"{selected_item['name']} stored in inventory.")
                    player_data["inventory"].append(selected_item["name"])
            else:
                shortage = selected_item["cost"] - player_data["gold"]
                print(f"\n[!] {config['vendor_name']} {config['fail_msg'].format(shortage=shortage)}")
        # Selling item
        elif choice == sell_choice:
            _handle_selling(player_data, config["vendor_type"], config["vendor_name"])
        # Leave shop
        elif choice == exit_choice:
            print(f"\n{config['exit_msg']}")
            break
        else:
            print("\n[!] Invalid selection number.")

# The blacksmith
def the_iron_hearth(player_data):
    run_merchant_shop(player_data, {
        "shop_name": "The Iron Hearth",
        "vendor_name": "Godwin",
        "vendor_type": "blacksmith",
        "story_flag": "met_godwin",
        "inventory": items.godwins_inventory,
        "initial_intro": "\nGodwin hammers away at the anvil, sparks flying.\nGodwin: \"Got steel for every hand. Assuming you've got the coin.\"",
        "returning_intro": "\nGodwin hammers away at the anvil, sparks flying.\nGodwin: \"Got steel for every hand. Assuming you've got the coin.\"",
        "exit_label": "Leave the forge",
        "exit_msg": "Godwin nods as you step away from the anvil.",
        "fail_msg": "frowns. You need {shortage}g more."
    })

# The woodwork shop
def the_yew_and_string(player_data):
    run_merchant_shop(player_data, {
        "shop_name": "The Yew & String",
        "vendor_name": "Thorne",
        "vendor_type": "fletcher",
        "story_flag": "met_thorne",
        "inventory": items.thornes_inventory,
        "initial_intro": "\nThe shop smells of pine shavings and beeswax.\nA lean elf with piercing eyes is carefully fletching an arrow.\nHe nods smoothly.\nThorne: \"Need to keep your distance, friend?\"",
        "returning_intro": "\nThe shop smells of pine shavings and beeswax.\nA lean elf with piercing eyes is carefully fletching an arrow.\nHe nods smoothly, this time with a warm smile.\nThorne: \"Welcome back, friend.\"",
        "exit_label": "Leave the store",
        "exit_msg": "Thorne continues fletching his arrow as you leave in silence.",
        "fail_msg": "raises an eyebrow. You need {shortage}g more."
    })

# The mage shop
def the_whispering_jar(player_data):
    run_merchant_shop(player_data, {
        "shop_name": "The Whispering Jar",
        "vendor_name": "Elara",
        "vendor_type": "magic",
        "story_flag": "met_elara",
        "inventory": items.elaras_inventory + items.consumables,
        "initial_intro": "\nA small cabin at the edge of Oakhaven, an eerie breeze passes as you enter.\nThe air here is thick with incense and hums with unseen energy.\nAn older woman draped in deep purple robes watches you.\nYou notice a glowing crystal ball on a shelf.\nCrystal Ball: \"The arcane calls to you, doesn't it?\"",
        "returning_intro": "\nA small cabin at the edge of Oakhaven, an eerie breeze passes as you enter.\nThe air here is thick with incense and hums with unseen energy.\nAn older woman draped in deep purple robes watches you.\nCrystal Ball: \"Back again? What is it this time?\"",
        "exit_label": "Leave the cabin",
        "exit_msg": "Elara softly hums with an odd smile as you leave her cabin.",
        "fail_msg": "chuckles. You need {shortage}g more."
    })

# The tailor
def the_second_skin(player_data):
    run_merchant_shop(player_data, {
        "shop_name": "The Second Skin",
        "vendor_name": "Perry",
        "vendor_type": "tailor",
        "story_flag": "met_perry",
        "inventory": items.perrys_inventory,
        "initial_intro": "\nThe smell of fine perfume and fresh linen fills the air.\nA slender man dressed in an impeccably sharp silk suit sizes you up.\nPerry: \"Darling, we have a lot of work to do. Look at those rags.\"",
        "returning_intro": "\nThe smell of fine perfume and fresh linen fills the air.\nPerry: \"Back again darling? What can I do for you this time?\"",
        "exit_label": "Leave the store",
        "exit_msg": "Perry lets out a little huff as you step away from the counter.",
        "fail_msg": "leans back, crosses their arms and looks you up and down. You need {shortage}g more."
    })

# The Inn
def the_hollow_oak(player_data):
    print("\n" + "="*50)
    print(" THE HOLLOW OAK ".center(50, "="))
    print("="*50)
    print("\nThe fire is roaring, the smell of roasted stew fills the air.")
    time.sleep(0.1)
    if player_data["story_flags"].get("met_silas_and_martha") == True:
        print("Silas: 'Welcome back! If you need anything just let myself or Martha know.'")
        time.sleep(3)
    else:
        print("The Innkeeper wipes a mug.")
        time.sleep(0.1)
        print("Older man: \"Need a hot bath, or a place to write your journal?\"")
        time.sleep(0.1)
        print("Older man: \"The name's Silas and that's Martha over there.\"")
        time.sleep(0.1)
        print("Silas: \"If you need anything, just let us know.\"\n")
        time.sleep(4)
        player_data["story_flags"]["met_silas_and_martha"] = True

    while True:
        print("-" * 50)
        # Health and gold display
        print(f"Current Health: {player_data['health']}/{player_data['max_health']} | Gold: {player_data['gold']}g")

        print("[1] Draw a hot bath (15g) - Restores Health")
        print("[2] Sleep until tomorrow - Advance Day & Rest")
        print("[3] Update Journal (Save Game)")
        print("[4] Inspect Gear & Inventory")
        print("[5] Leave the Inn")

        choice = input("\nEnter your choice: ").strip()
        # Bath - Heal character
        if choice == "1":
            if player_data["health"] >= player_data["max_health"]:
                print("\n[!] Silas: \"You look in tip top shape already, friend. Save your coin for when you're bleeding!\"")
            elif player_data["gold"] < 15:
                print("\n[!] Martha: \"Water ain't free to heat, friend. Come back with coin.\"")
            else:
                player_data["gold"] -= 15
                player_data["health"] = player_data["max_health"]
                print("\nYou sink into a steaming copper tub. The aches of the road wash away. Health fully restored!")

        # Rest until next day
        elif choice == "2":
            player_data["day"] += 1
            player_data["health"] = player_data["max_health"]
            print(f"\nYou rest until morning. Day {player_data['day']} begins!")
            if player_data["day"] >= 14:
                player_data["location"] = "Oakhaven"
                break

        # Save game
        elif choice == "3":
            player_data["location"] = "The Hollow Oak"
            save_manager.save_game(player_data)
            print("\n[!] You take a moment to write down your journey.")
            time.sleep(2)
            print("Game Saved!")
            time.sleep(1.5)

        # Inventory manager
        elif choice == "4":
            while True:
                print("\n" + "-"*50)
                print(" YOUR GEAR & BACKPACK ".center(50, "-"))
                print("-"*50)
                print(f"Weapon: {player_data['weapon']} (+{player_data['equipped_damage']} DMG)")
                print(f"Armour: {player_data['armor']} (+{player_data['equipped_defence']} DEF)")
                print("\nBackpack:")

                # Checking if backpack is empty
                if len(player_data["inventory"]) == 0:
                    print("  (Empty)")
                else:
                    for i, item_name in enumerate(player_data["inventory"], 1):
                        print(f"  [{i}] {item_name}")

                print("\n[1] Equip an item from Backpack")
                print("[2] Return to Silas")
                inv_choice = input("Choice: ").strip()

                if inv_choice == "1":
                    if len(player_data["inventory"]) == 0:
                        print("\n[!] Your backpack is empty.")
                    else:
                        equip_idx = input(f"Enter the number of the item to equip (1-{len(player_data['inventory'])}): ").strip()
                        if equip_idx.isdigit() and 1 <= int(equip_idx) <= len(player_data["inventory"]):
                            selected_name = player_data["inventory"].pop(int(equip_idx) - 1)
                            all_items = items.all_items
                            found_item = next((item for item in all_items if item["name"] == selected_name), None)
                            story_items = ["The Chronos Core", "Parchment Map", "Commander's Banner", "Sunken Relic", "Obsidian Shard"]
                            if selected_name in story_items:
                                print(f"\n[!] You examine {selected_name}. You should hold onto this, it might come in handy later.")
                                player_data["inventory"].append(selected_name)
                            elif found_item:
                                if found_item.get("damage", 0) > 0:
                                    if player_data['weapon'] not in ["Fists", "None", "Rags"]: 
                                        print(f"\nYou put away your {player_data['weapon']}.") 
                                        player_data["inventory"].append(player_data["weapon"]) 
                                    player_data["weapon"] = found_item["name"]
                                    player_data["equipped_damage"] = found_item["damage"]
                                    print(f"Weapon {player_data['weapon']} equipped!")
                                elif found_item.get("defence", 0) > 0:
                                    if player_data['armor'] not in ["Fists", "None", "Rags"]: 
                                        print(f"\nYou put away your {player_data['armor']}.") 
                                        player_data["inventory"].append(player_data["armor"]) 
                                    player_data["armor"] = found_item["name"]
                                    player_data["equipped_defence"] = found_item["defence"]
                                    print(f"{player_data['armor']} equipped!")
                                else:
                                    print(f"\n[!] {selected_name} isn't meant for combat. It looks valuable, maybe you should sell it to a merchant.")
                                    player_data["inventory"].append(selected_name)
                            elif "Potion" in selected_name or "Salve" in selected_name or "Elixir" in selected_name:
                                print(f"\n[!] {selected_name} is a consumable. You tuck it safely back into your bag for when you need it.")
                                player_data["inventory"].append(selected_name)
                            else:
                                print(f"\n[!] {selected_name} cannot be equipped. It might fetch a good price at the market.")
                                player_data["inventory"].append(selected_name)
                        else:
                            print("\n[!] Invalid selection.")
                elif inv_choice == "2":
                    print("\nYou close your bag.")
                    break
                else:
                    print("\n[!] Invalid choice.")
        elif choice == "5":
            print("\nYou step back out into the bustling town square.")
            player_data["location"] = "Oakhaven"
            return player_data
        else:
            print("\n[!] Please select a valid option.")
    return player_data