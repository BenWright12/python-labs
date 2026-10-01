import random
import time
from scripts import menus

# Death check helper function
def check_player_death(player_data, death_reason="You have succumbed to your injuries."):
    if player_data["health"] <= 0:
        player_data["health"] = 0
        action = menus.display_game_over(death_reason, player_data)
        return action
    return False

# Stat modifier
def get_modifier(stat_value):
    # Mimicking D&D and BG3 stat modifier
    # E.g. 10 = +0 | 12 = +1 | 14 = +2 | 16 = +3
    modifier = (stat_value - 10) // 2
    return modifier

# Weapon scaling
def get_player_attack_bonus(player_data):
    weapon_name = player_data["weapon"].lower()
    # Magic weapons use intelligence (INT)
    if any(word in weapon_name for word in ["staff", "grimoire", "wand", "tome", "crystal", "orb", "rod", "scepter"]):
        scaling_stat = "INT"
    # Finesse & ranged weapons use agility (AGI)
    elif any(word in weapon_name for word in ["bow", "dagger", "knife", "rapier", "crossbow", "dart", "shiv"]):
        scaling_stat = "AGI"
    # Everything else (swords, maces, clubs, axes) uses strength (STR)
    else:
        scaling_stat = "STR"
    # Find the modifier for whatever stat the weapon demands!
    return get_modifier(player_data["stats"][scaling_stat])

# The combat loop
def start_combat(player_data, enemy):
    player_data["fled"] = False
    print("\n" + "="*40)
    print(f" BATTLE: {enemy['name'].upper()} ".center(40, "="))
    print("="*40)
    print(enemy['description'])
    time.sleep(1.5)
    # Giving the enemy their temporary health pool
    enemy_hp = enemy["health"]

    while player_data["health"] > 0 and enemy_hp > 0:
        print("\n" + "-"*30)
        print(f"Your HP: {player_data['health']}/{player_data['max_health']}  |  {enemy['name']} HP: {enemy_hp}/{enemy['health']}")
        print("-"*30)
        print("[1] Attack")
        print("[2] Flee (Agility Check)")
        
        choice = input("\nYour move: ").strip()
        
        if choice == "1":
            # Player attacks
            stat_bonus = get_player_attack_bonus(player_data) 
            dice_roll = random.randint(1, 6) # Roll a D6 for variance
            gross_damage = player_data["equipped_damage"] + stat_bonus + dice_roll
            net_damage = gross_damage - enemy["defence"]
            if net_damage < 1: 
                net_damage = 1 
            enemy_hp -= net_damage
            print(f"\n> You strike with your {player_data['weapon']} for {net_damage} damage!")
            time.sleep(1.5)
            # Did the enemy die?
            if enemy_hp <= 0:
                print(f"\nThe {enemy['name']} collapses! You are victorious.")
                print(f"Loot recovered: {enemy['gold']}g")
                player_data["gold"] += enemy["gold"]
                time.sleep(2)
                return player_data
            # Enemy attack
            enemy_roll = random.randint(1, 6)
            enemy_gross = enemy["damage"] + enemy_roll
            enemy_net = enemy_gross - player_data.get("equipped_defence", 0)
            if enemy_net < 1: 
                enemy_net = 1
            player_data["health"] -= enemy_net
            print(f"> The {enemy['name']} strikes back for {enemy_net} damage!")
            time.sleep(1.5)
            # Did the player die?
            if player_data["health"] <= 0:
                break
        elif choice == "2":
            # Roll a d20 and add the agility modifier 
            flee_roll = random.randint(1, 20) + get_modifier(player_data["stats"]["AGI"])
            print(f"\n> You attempt to flee! (Agility Roll: {flee_roll} | Target: 10)")
            time.sleep(1.5)
            if flee_roll >= 10:
                print("> You successfully slip away from the fight!")
                player_data["fled"] = True
                time.sleep(1.5)
                return player_data
            else:
                print(f"> The {enemy['name']} blocks your path!")
                # Failing penalty
                enemy_roll = random.randint(1, 6)
                enemy_net = (enemy["damage"] + enemy_roll) - player_data.get("equipped_defence", 0)
                if enemy_net < 1: enemy_net = 1
                player_data["health"] -= enemy_net
                print(f"> The {enemy['name']} strikes your back for {enemy_net} damage!")
                time.sleep(1.5)
                if player_data["health"] <= 0:
                    break
        else:
            print("\n[!] Invalid choice. The enemy approaches!")
            continue
    return player_data