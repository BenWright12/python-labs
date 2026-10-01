import time

classes = {
    "Warrior": {
        "stats": {"STR": 15, "AGI": 10, "INT": 8, "CHA": 9},
        "health": 115,
        "weapon": "Iron Longsword",
        "equipped_damage": 5,
        "armor": "Chainmail",
        "equipped_defence": 3,
        "description": "A sturdy fighter who relies on raw strength and heavy strikes."
    },
    "Rogue": {
        "stats": {"STR": 9, "AGI": 15, "INT": 10, "CHA": 12},
        "health": 85,
        "weapon": "Twin Daggers",
        "equipped_damage": 3,
        "armor": "Leather Tunic",
        "equipped_defence": 2,
        "description": "A nimble shadow, using speed and precision to outmaneuver foes."
    },
    "Mage": {
        "stats": {"STR": 8, "AGI": 11, "INT": 16, "CHA": 11},
        "health": 70,
        "weapon": "Oak Staff",
        "equipped_damage": 3,
        "armor": "Scholar Robes",
        "equipped_defence": 1,
        "description": "A scholar of the arcane arts, wielding powerful magic from afar."
    },
    "Paladin": {
        "stats": {"STR": 14, "AGI": 8, "INT": 10, "CHA": 14},
        "health": 120,
        "weapon": "Heavy Mace",
        "equipped_damage": 4,
        "armor": "Steel Plate",
        "equipped_defence": 4,
        "description": "A holy crusader clad in heavy armor, balancing might and faith."
    },
    "Ranger": {
        "stats": {"STR": 11, "AGI": 14, "INT": 11, "CHA": 9},
        "health": 90,
        "weapon": "Longbow",
        "equipped_damage": 4,
        "armor": "Hunter's Cloak",
        "equipped_defence": 2,
        "description": "A master of the wilds, striking with deadly accuracy from a distance."
    },
    "Mercenary": {
        "stats": {"STR": 13, "AGI": 13, "INT": 9, "CHA": 10},
        "health": 100,
        "weapon": "Bastard Sword",
        "equipped_damage": 4,
        "armor": "Studded Leather",
        "equipped_defence": 2,
        "description": "A battle hardened veteran, highly adaptable and well rounded."
    },
    "Wretch": {
        "stats": {"STR": 10, "AGI": 10, "INT": 10, "CHA": 10},
        "health": 80,
        "weapon": "Wooden Club",
        "equipped_damage": 1, 
        "armor": "Loincloth",
        "equipped_defence": 0,
        "description": "A poor soul with nothing but a club and a will to survive. A blank slate."
    }
}

# Class selection and stat allocation
def build_character(profile_data):
    print(f"\n--- Waking up {profile_data['name']} ---")
    time.sleep(1)
    # Class selection
    while True:
        box_width = 87
        print("\n" + "=" * box_width)
        print(" AVAILABLE CLASSES ".center(box_width, "="))
        print("=" * box_width)
        print(f"*{' ' * (box_width - 2)}*")
        
        for class_name in classes.keys():
            desc = classes[class_name]["description"]
            weapon = classes[class_name]["weapon"]
            dmg = classes[class_name]["equipped_damage"]
            armour = classes[class_name]["armor"]
            defence = classes[class_name]["equipped_defence"]
            line1 = f"[ {class_name.upper()} ]"
            line2 = desc
            line3 = f"Starting Gear: {weapon} (+{dmg} DMG) | {armour} (+{defence} DEF)"
            print(f"*  {line1.ljust(box_width - 6)}  *")
            print(f"*  {line2.ljust(box_width - 6)}  *")
            print(f"*  {line3.ljust(box_width - 6)}  *")
            print(f"*{' ' * (box_width - 2)}*")
            time.sleep(0.1)
        print("=" * box_width + "\n")
        chosen_class = input("Choose your class: ").capitalize()

        if chosen_class in classes:
            profile_data["class"] = chosen_class
            profile_data["weapon"] = classes[chosen_class]["weapon"] 
            profile_data["equipped_damage"] = classes[chosen_class]["equipped_damage"] 
            profile_data["armor"] = classes[chosen_class]["armor"] 
            profile_data["equipped_defence"] = classes[chosen_class]["equipped_defence"] 
            profile_data["stats"] = classes[chosen_class]["stats"].copy() 
            profile_data["health"] = classes[chosen_class]["health"] 
            profile_data["max_health"] = classes[chosen_class]["health"] 
            break
        else:
            print("\n[!] Invalid class!")
            time.sleep(0.5)
            print("Please select a class name e.g. 'Warrior' or 'Rogue'.")
            time.sleep(1.75)
            print()
    print(f"\n{profile_data['name']} is a {profile_data['class']}, equipped with a {profile_data['weapon']} (+{profile_data['equipped_damage']} DMG) and wearing {profile_data['armor']} (+{profile_data['equipped_defence']} DEF).")
    # Bonus stat allocation
    time.sleep(1.25)
    print(f"\nYou have 5 bonus points to shape {profile_data['name']}'s destiny!")
    time.sleep(1.75)

    bonus_points = 5
    while bonus_points > 0:
        print(f"\nBonus points remaining: {bonus_points}")
        print(f"Current Stats: {profile_data['stats']}")
        upgrade = input("Which stat would you like to upgrade: ").upper()

        if upgrade in profile_data["stats"]:
            while True:
                amount_str = input(f"Select how many points you would like allocated in {upgrade}: ")
                if amount_str.isdigit():
                    amount = int(amount_str)
                    if amount == 0:
                        break
                    elif amount > 0 and amount <= bonus_points:
                        profile_data["stats"][upgrade] += amount
                        bonus_points -= amount
                        break
                    else:
                        print(f"\n[!] Invalid number. You can only spend between 1 and {bonus_points} points.")
                else:
                    print("\n[!] Please type a number (e.g., 2).")
        else:
            print("\n[!] Invalid stat. Please type STR, AGI, INT, or CHA.")
            time.sleep(1.75)

    print("\n" + "=" * 52)
    print(" CHARACTER AWAKENED ".center(52, "="))
    print("=" * 52)
    print(f" Name:  {profile_data['name']}")
    print(f" Class: {profile_data['class']}")
    print(f" Gear:  {profile_data['weapon']} (+{profile_data['equipped_damage']} DMG) & {profile_data['armor']} (+{profile_data['equipped_defence']} DEF)")
    print(f" Stats: {profile_data['stats']}")
    print("=" * 52 + "\n")
    print(f"The Guild awaits you, {profile_data['name']}...")
    return profile_data