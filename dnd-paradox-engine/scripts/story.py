import time
from scripts import save_manager

def print_pause(text, delay=0.2):
        print(text)
        time.sleep(delay)

# Prologue to main mission
def time_loop_intro(player_data):
    if player_data.get("story_flags", {}).get("seen_warning", False):
        return player_data
    print("\n" + "~" * 50)
    print_pause("The downpour over Oakhaven is relentless.")
    print_pause(f"Cold rain soaks through your {player_data['armor']} as you trudge down the cobblestone street.")
    print_pause("In the distance, the wooden sign of The Adventurer's Guild sways in the gale.")
    print_pause("This is it. Your first day as a rookie adventurer.\n")
    time.sleep(2)

    print_pause("[!] ...", 1.5)
    print_pause("Suddenly, the heavy thrum of falling rain stops.", 1.5)
    print_pause("A droplet hangs frozen two inches in front of your eyes.")
    print_pause("The howling wind drops into total, suffocating silence.\n", 2.0)
    time.sleep(2)

    print("=" * 50)
    print_pause("A tear in reality ignites behind you with violent sparks.")
    print_pause("The air turns to ozone. A heavy, bloodied figure crashes onto the stone.")
    print_pause(f"They wear shattered {player_data['armor']}, covered in scars... their face is yours.")
    print("=" * 50 + "\n")
    time.sleep(2)

    print_pause("Your future self grips your collar with trembling, blood stained hands.")
    print_pause("Future You (gasping): 'Listen to me... there's no time...'")
    print_pause("Future You: 'In exactly 14 days, there is going to be a dungeon break in the middle of town.'")
    print_pause("Future You: 'Thane falls at the front gate. Cassia is betrayed.'")
    print_pause("Future You: 'DO NOT trust the client with the Silver Mask!'\n", 3.5)

    print_pause("Your future self shoves a cold, pulsating obsidian sphere into your palm.")
    print_pause(">>> YOU RECEIVED: [The Chronos Core] <<<", 1.5)
    print_pause("\nFuture You: 'Change... the outcome...'")
    
    print_pause("Before you can speak, your future self disintegrates into silver dust.")
    print_pause("The dust scatters. Time snaps back into motion, rain slams into the stone.")
    print_pause("The Chronos Core hums softly in your grip before vanishing beneath your cloak.\n")
    player_data["inventory"].append("The Chronos Core")
    print("~" * 50)
    time.sleep(4)
    player_data["story_flags"]["seen_warning"] = True

    while True:
        enter = input("Press 'Y' to walk into the Guild...").strip().upper()
        if enter == "Y":
            break
        else:
            print("\n[!] Please type 'Y'")

# Day 14 dungeon outbreak - The branching finale of the game.
# - Returns "loop" if the player gets the tragic ending, or "menu" for game over/victory.
def dungeon_break_event(player_data):
    """
    An epic multi-stage finale. Uses player stats, equipment, and choices to determine 
    who survives the siege of Oakhaven.
    """
    print("\n" + "!" * 60)
    print(" THE DUNGEON BREAK: DAY 14 ".center(60, "!"))
    print("!" * 60 + "\n")
    
    print_pause("The ground violently shakes beneath your boots. The sky turns a sickening ash-grey.", 1.2)
    print_pause("A deafening roar shatters the air. The 14 days are up.\n", 1.2)
    
    print_pause("The town square splits open! A massive void rift tears through the cobblestones.", 1.5)
    print_pause("Monsters pour into Oakhaven in an endless, shrieking tide.\n", 1.2)
    
    # Stage 1 - deciding who lives and who dies
    print_pause("Through the smoke and panic, you spot two simultaneous crises:")
    print_pause("1. EAST GATE: Guard Captain Thane is pinned by a massive Void Behemoth!")
    print_pause("2. WEST PLAZA: Cassia is surrounded by cultists wearing Silver Masks preparing a ritual!")
    
    thane_alive = False
    cassia_alive = False
    
    stats = player_data.get("stats", {})
    str_stat = stats.get("STR", 10)
    agi_stat = stats.get("AGI", 10)
    int_stat = stats.get("INT", 10)
    cha_stat = stats.get("CHA", 10)
    
    print("\n" + "=" * 50)
    print(" [1] Rush East Gate to rescue Guard Captain Thane")
    print(" [2] Rush West Plaza to intercept the Silver Mask Cultists")
    print(" [3] [AGI 16+] Overclock Chronos Core: Sprint to intervene at both!")
    print(" [4] [CHA 16+] Rally the Militia: Order militia to hold West while you charge East!")
    print("=" * 50)
    
    while True:
        choice = input("\nEnter your decision (1-4): ").strip()
        
        if choice == '1':
            print_pause("\nYou charge East, drawing your weapon as you leap into the fray!")
            print_pause("You strike the Void Behemoth, driving it back just before its claws crush Thane.")
            print_pause("Thane: \"I had it under control, kid... but good timing!\" he grunts, raising his shield.")
            print_pause("Across the town, a chilling scream echoes. Cassia is overwhelmed by the cultists.")
            thane_alive = True
            break
            
        elif choice == '2':
            print_pause("\nYou sprint West, severing the ritual binding circle with a sweeping strike!")
            print_pause("You cut down two zealots, freeing Cassia to cast a protective barrier.")
            print_pause("Cassia: \"They were opening a second breach... thank you!\"")
            print_pause("From the East Gate, a violent collapse echoes. Thane's lines are broken; the Captain falls.")
            cassia_alive = True
            break
            
        elif choice == '3':
            if agi_stat >= 16:
                print_pause("\nYour Agility is extraordinary! You activate the Chronos Core, accelerating time.")
                print_pause("You hurl a throwing blade that interrupts the cult ritual at the West Plaza...")
                print_pause("...and in the same heartbeat, you dive across the cobblestones to intercept the Behemoth at the East Gate!")
                print_pause("Both Thane and Cassia stand side by side, weapons drawn and ready!")
                thane_alive = True
                cassia_alive = True
                break
            else:
                print_pause("\n[!] You lack the required Agility (16 AGI needed). You stumble mid sprint!")
                print_pause("The delay is disastrous. You arrive too late to save either of them.")
                break
                
        elif choice == '4':
            if cha_stat >= 16:
                print_pause("\nYour high Charisma inspires the panicked city guard!")
                print_pause("You shout: \"Militia! Form a shield wall at West Plaza! Cover Cassia!\"")
                print_pause("Inspired by your leadership, the guards hold the line at West Plaza while you head East to pull Thane from the rubble!")
                print_pause("Your strategic command saves both Thane and Cassia!")
                thane_alive = True
                cassia_alive = True
                break
            else:
                print_pause("\n[!] Your voice is drowned out in the chaos (16 CHA needed). The guards scatter in fear!")
                print_pause("Without direction, both positions crumble.")
                break
        else:
            print("[!] Make a choice! Oakhaven is burning!")

    # Stage 2 - Wave battle
    print("\n" + "!" * 60)
    print(" STAGE 2: THE SIEGE OF OAKHAVEN PLAZA ".center(60, "!"))
    print("!" * 60 + "\n")
    
    print_pause("A wave of Rift Vanguard monsters charges into the central plaza.")
    print_pause(f"Current Health: {player_data['health']}/{player_data['max_health']} HP")
    
    print("\nHow do you engage the incoming horde?")
    print(" [1] Direct Combat: Fight through the horde using your equipped weapon and armour.")
    print(" [2] Arcane Trap [INT 14+]: Trigger the ley line nodes in the plaza to obliterate the wave.")
    print(" [3] Chronos Rewind: Sacrifice 15 HP to manipulate time and force the horde into a bottleneck.")
    
    wave_choice = input("\nEnter tactic (1-3): ").strip()
    
    if wave_choice == '2' and int_stat >= 14:
        print_pause("\nYou spot the ancient magic runes embedded in Oakhaven's cobblestones.")
        print_pause("Channeling your Intelligence, you ignite the runes, causing a arcane blast that incinerates the horde instantly!")
    elif wave_choice == '3':
        print_pause("\nYou force the Chronos Core to rewind local time by three seconds.")
        player_data['health'] -= 15
        if player_data['health'] <= 0:
            print("\n* The strain of chronos tears your mortal form apart... *")
            return "loop"
        print_pause("The wave is thrown into confusion as time loops, allowing you to pick them off effortlessly! (-15 HP)")
    else:
        print_pause("\nYou clash directly with the Void Vanguard!")
        # Combat damage based on player armour and STR
        damage_taken = max(5, 30 - (str_stat // 2) - player_data.get('equipped_defence', 0))
        player_data['health'] -= damage_taken
        print_pause(f"You slash through the beast, taking {damage_taken} damage in the grueling clash!")
        print_pause(f"Remaining HP: {player_data['health']}/{player_data['max_health']}")

    if player_data['health'] <= 0:
        print("\n* Your wounds are too severe. Darkness consumes your vision... *")
        return "loop"

    # Stage 3 - The Rift Lord final battle
    print("\n" + "!" * 60)
    print(" FINAL STAGE: THE RIFT LORD ".center(60, "!"))
    print("!" * 60 + "\n")
    
    print_pause("The center of the rift ruptures completely.")
    print_pause("Emerging from the abyssal flames is the Rift Lord. A titan clad in obsidian plate, wielding a massive void greatsword.", 2.0)
    
    if thane_alive and cassia_alive:
        print_pause("\nThane raises his shield: \"We fight together! For Oakhaven!\"")
        print_pause("Cassia empowers your weapon with radiant arcane energy!")
    elif thane_alive:
        print_pause("\nThane stands beside you: \"Let's take this bastard down together!\"")
    elif cassia_alive:
        print_pause("\nCassia casts a defensive barrier around you: \"I'll cover your flank!\"")
        
    print("\n" + "=" * 50)
    print(" [1] EXECUTE COMBAT ASSAULT: Charge the Rift Lord with full force!")
    print(" [2] CHRONOS SACRIFICE: Overcharge the Chronos Core to seal the rift from the inside.")
    print("=" * 50)
    
    final_choice = input("\nSelect your final action (1-2): ").strip()
    
    if final_choice == '1':
        print_pause("\nYou unleash your full power against the Rift Lord!")
        
        # Win condition logic based on HP, Stats, and surviving Allies
        effective_power = player_data['health'] + (str_stat * 2) + (agi_stat * 2) + (int_stat * 2) + (cha_stat * 2)
        if thane_alive: effective_power += 40
        if cassia_alive: effective_power += 40
        
        print_pause("Steel meets void magic in a blinding flash of light!...")
        time.sleep(2)
        
        if effective_power >= 120:
            print_pause("\nWith a decisive strike, you shatter the Rift Lord's obsidian greatsword!")
            print_pause("You drive your blade deep into its core. The beast shrieks as it turns to ash!")
            print_pause("The void rift collapses in on itself and vanishes.\n", 2.0)
            
            if thane_alive and cassia_alive:
                # Ending 1 - the perfect ending
                print("*" * 60)
                print(" ENDING: THE GOLDEN PATH ".center(60))
                print("*" * 60)
                print_pause("The ash grey clouds part, allowing sunlight to warm Oakhaven once more.")
                print_pause("Thane and Cassia clasp your shoulder. You broke the time loop, saved your friends, and became a legend.")
            else:
                # Ending 2 & 3 - the bittersweet ending
                survivor = "Thane" if thane_alive else "Cassia"
                fallen = "Cassia" if thane_alive else "Thane"
                print("*" * 60)
                print(" ENDING: A HEAVY TOLL ".center(60))
                print("*" * 60)
                print_pause("The town is saved, but the cost was painful.")
                print_pause(f"{survivor} stands beside you in silence, gazing at the spot where {fallen} fell.")
                print_pause("Oakhaven will rebuild, but victory carries a lingering sorrow.")
            player_data["game_cleared"] = True
            save_manager.save_game(player_data)
            return "menu"
        else:
            # Ending 4 - the time loop continues 
            print_pause("\nThe Rift Lord's strength overwhelms you. Its blade shatters your defence!")
            print("*" * 60)
            print(" ENDING: THE TRAGIC LOOP ".center(60))
            print("*" * 60)
            print_pause("As Oakhaven falls to the horde, you collapse onto the cobblestones.")
            print_pause("With your final breath, you clutch the Chronos Core, channeling your soul to send your memory back 14 days...")
            return "loop"
            
    elif final_choice == '2':
        # Ending 5 - the ultimate sacrifice
        print_pause("\nYou realise that raw weapon force isn't enough to guarantee safety.")
        print_pause("You leap directly into the center of the rift, driving the Chronos Core into its heart!")
        print_pause("A blinding explosion of silver light implodes the rift, erasing the Rift Lord instantly.", 2.5)
        
        print("\n" + "*" * 60)
        print(" ENDING: THE MARTYR'S STATUE ".center(60))
        print("*" * 60)
        print_pause("The rift is sealed forever, but your physical form is dispersed into time.")
        print_pause("Years later, in the center of Oakhaven Plaza, a bronze statue stands in your honour.")
        print_pause("The citizens never forgot the hero who gave everything to save them.")
        player_data["game_cleared"] = True
        save_manager.save_game(player_data)
        return "menu"
        
    else:
        print("[!] Hesitation means death! The Rift Lord strikes!")
        return "loop"