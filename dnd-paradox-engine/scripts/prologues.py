import time
from scripts import mechanics
from scripts import entities

# Print text and waiting time function
def print_pause(text, delay=0.1):
    print(text)
    time.sleep(delay)

# Error handling
def get_choice(prompt, options):
    while True:
        print("\n" + prompt)
        for i, option in enumerate(options, 1):
            print(f"[{i}] {option}")
        
        choice = input("Enter a number: ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(options):
            return int(choice)
        print("[!] Invalid choice. Try again.")

def warrior(player_data):
    print_pause("\n" + " ORIGIN: THE WARRIOR ".center(50, "-"))
    print_pause("The mud is thick on the Northern Road. You were hired to guard a merchant caravan.")
    print_pause("The ambush happened fast. Goblins poured from the treeline.")
    print_pause("Beside you, a massive fighter with scarred knuckles laughs as he punches a goblin's teeth in.")
    print_pause("Thane: 'Keep your guard up! They're flanking the wagons!'")
    time.sleep(3)

    choice = get_choice(
        "The chaos of the ambush surrounds you. What is your priority?",
        ["Save a wounded guard pinned by a goblin.", "Protect the merchant's valuable cargo.", "Charge the Goblin Scrapper head on."]
    )
    
    if choice == 1:
        print_pause("\nYou tackle the goblin off the guard, taking a shallow cut to your arm but saving his life.")
        print_pause("Thane grunts in approval. 'Good heart. Coin ain't worth blood.'")
        print_pause("The grateful guard presses a small vial into your hand.")
        player_data["story_flags"]["saved_caravan_guard"] = True
        player_data["health"] -= 5
        if player_data["health"] <= 0:
            action = mechanics.check_player_death(player_data, "The goblin's blade cuts deeper than expected. You bleed out on the Northern Road.")
            player_data["game_over_action"] = action
            return player_data
        player_data["inventory"].append("Minor Healing Potion")
    elif choice == 2:
        print_pause("\nYou stomp out the fire, saving the merchant's precious silks.")
        print_pause("The merchant promises you a bonus, though Thane looks at you with a hint of disgust.")
        player_data["story_flags"]["prioritised_coin"] = True
        player_data["gold"] += 50
    else:
        player_data = mechanics.start_combat(player_data, entities.prologue_enemies["Goblin Scrapper"])
        if player_data["health"] <= 0:
            action = mechanics.check_player_death(player_data, "You died on the Northern Road before your journey even began.")
            player_data["game_over_action"] = action
            return player_data
        elif player_data["health"] > 0:
            print_pause("You pry a crude, jagged dagger from its cold hands.")
            player_data["story_flags"]["fought_goblin"] = True
            player_data["inventory"].append("Rusty Goblin Blade")
    time.sleep(3)
    print_pause("\nWith the ambush cleared, the ruined caravan limps toward the nearest settlement...")
    print_pause("The walled town of Oakhaven.")
    time.sleep(2)
    return player_data

def rogue(player_data):
    print_pause("\n" + " ORIGIN: THE ROGUE ".center(50, "-"))
    print_pause("A noble's estate in the capital. The heist was supposed to be easy.")
    print_pause("But the alarms are blaring. You are cornered in the rainy courtyard.")
    print_pause("From the shadows on the wall, a cloaked woman drops down. Lyra.")
    print_pause("Lyra: 'You made a lot of noise for a thief. Need a way out?'")
    time.sleep(3)
    
    choice = get_choice(
        "She offers a grapple line, but points at the heavy jewelled chalice in your pack.",
        ["Toss her the chalice in exchange for the escape route.", "Refuse and fight the approaching Capital Guard.", "Trick her: Toss a fake pouch and take the rope."]
    )
    
    if choice == 1:
        print_pause("\nYou toss her the loot. She smirks, hoists you up the wall, and you escape into the night.")
        print_pause("Lyra: 'Smart move. See you around... if you live.'")
        player_data["story_flags"]["allied_lyra"] = True
    elif choice == 2:
        print_pause("\nYou draw your weapon! The Capital Guard is heavily armoured, and the fight is brutal.")
        player_data = mechanics.start_combat(player_data, entities.prologue_enemies["Capital Guard"])
        if player_data["health"] <= 0:
            action = mechanics.check_player_death(player_data, "The Capital Guard strikes you down in the rainy courtyard.")
            player_data["game_over_action"] = action
            return player_data
        elif player_data["health"] > 0:
            print_pause("You escape through the sewers, battered and bruised. Lyra's mocking laughter echoes from above.")
            player_data["story_flags"]["fought_guard"] = True
            player_data["inventory"].append("Jewelled Chalice")
    else:
        print_pause("\nYou toss a heavy pouch of rocks. By the time she realises, you've climbed her rope and vanished.")
        print_pause("You kept the chalice, but Lyra screams a curse into the night. You've made a dangerous enemy.")
        player_data["story_flags"]["betrayed_lyra"] = True
        player_data["inventory"].append("Jewelled Chalice")
    time.sleep(3)
    print_pause("\nThe capital is too hot now. You need to lay low at the edge of the map.")
    print_pause("You pack your things and head for a rainy frontier town called Oakhaven.")
    time.sleep(2)
    return player_data

def mage(player_data):
    print_pause("\n" + " ORIGIN: THE MAGE ".center(50, "-"))
    print_pause("The High Tower of Sorcery has expelled you. Your research was deemed 'too dangerous'.")
    print_pause("As you pack your chambers, the Grand Enchanter's guards approach to escort you out.")
    time.sleep(2)
    
    choice = get_choice(
        "Your forbidden grimoire sits on the desk. If caught with it, you'll be imprisoned.",
        ["Slip the grimoire into your robes.", "Leave it behind and accept your exile peacefully.", "Absorb the book's raw magic before they enter."]
    )
    
    if choice == 1:
        print_pause("\nYou conceal the heavy tome. If the Order finds out, you will be hunted.")
        player_data["inventory"].append("Forbidden Grimoire")
        player_data["story_flags"]["hunted_by_mages"] = True
    elif choice == 2:
        print_pause("\nYou leave the book. The guards nod respectfully. You leave with a clear conscience, but empty hands.")
        player_data["story_flags"]["honourable_exile"] = True
        player_data["gold"] += 20 
    else:
        print_pause("\nYou press your hands to the pages, absorbing the volatile arcane energy!")
        print_pause("The book crumbles to ash. The raw power sears your veins, leaving you permanently scarred but surging with magic.")
        player_data["story_flags"]["absorbed_grimoire"] = True
        player_data["health"] -= 15
        if player_data["health"] <= 0:
            action = mechanics.check_player_death(player_data, "The volatile arcane energy tears your mortal form apart.")
            player_data["game_over_action"] = action
            return player_data
        player_data["inventory"].append("Ashen Crystal")
    time.sleep(3)
    print_pause("\nTo practice your arts freely, you must go where the Tower's reach ends.")
    print_pause("Rumours of magical anomalies point to a frontier town: Oakhaven.")
    time.sleep(2)
    return player_data

def paladin(player_data):
    print_pause("\n" + " ORIGIN: THE PALADIN ".center(50, "-"))
    print_pause("Your holy order has dispatched you to the frontier to investigate rumours of dark magic.")
    print_pause("On the road, you catch a starving peasant who stole supplies from your camp.")
    time.sleep(3)
    
    choice = get_choice(
        "The penalty for theft against the Order is severe. What is your judgment?",
        ["Show mercy and give them food.", "Uphold the law. Bind them for the magistrate.", "Interrogate them roughly about local dangers."]
    )
    
    if choice == 1:
        print_pause("\nYou hand the thief a ration. They weep, bless your name, and hand you a well kept sword.")
        player_data["story_flags"]["merciful_knight"] = True
        player_data["inventory"].append("Peasant's Sword")
    elif choice == 2:
        print_pause("\nThe law is absolute. You bind their hands. Justice must be blind.")
        print_pause("You turn them in at the nearest tollhouse and collect a small bounty.")
        player_data["story_flags"]["strict_law"] = True
        player_data["gold"] += 30
    else:
        print_pause("\nYou demand information. Terrified, they confess to a Desperate Bandit ambush ahead.")
        print_pause("You ride ahead and spring the trap early!")
        player_data = mechanics.start_combat(player_data, entities.prologue_enemies["Desperate Bandit"])

        if player_data["health"] <= 0:
            action = mechanics.check_player_death(player_data, "You fall to the bandits' ambush before your holy quest truly begins.")
            player_data["game_over_action"] = action
            return player_data
        elif player_data["health"] > 0:
            print_pause("You secure the road, cleaning your blade in the rain.")
            player_data["story_flags"]["fought_bandits"] = True
            player_data["inventory"].append("Bandit's Silver Ring")
    time.sleep(3)
    print_pause("\nYou continue your march into the worsening weather.")
    print_pause("Your holy symbol hums with warning as you approach the gates of Oakhaven.")
    time.sleep(2)
    return player_data

def ranger(player_data):
    print_pause("\n" + " ORIGIN: THE RANGER ".center(50, "-"))
    print_pause("You've been tracking a monstrous bear with unnatural, glowing purple veins.")
    print_pause("In the dense woods, you cross paths with another tracker studying the footprints.")
    print_pause("Cassia: 'You're stepping on the trail. This beast is corrupted by dungeon spores.'")
    time.sleep(3)
    
    choice = get_choice(
        "She seems to know more about this corruption than you do.",
        ["Offer to team up and share the bounty.", "Tell her to step aside, this is your kill.", "Set a snare trap and use her as bait."]
    )
    
    if choice == 1:
        print_pause("\nYou hunt together. Cassia's knowledge of the terrain proves invaluable.")
        print_pause("Cassia: 'Not bad. I'm heading to a guild in town. Maybe we'll work together again.'")
        player_data["story_flags"]["befriended_cassia"] = True
        player_data["gold"] += 25
    elif choice == 2:
        print_pause("\nYou push past her and face the Corrupted Cub alone. It fights with unnatural ferocity!")
        player_data = mechanics.start_combat(player_data, entities.prologue_enemies["Corrupted Cub"])
        if player_data["health"] <= 0:
            action = mechanics.check_player_death(player_data, "The corrupted beast tears you limb from limb in the dense woods.")
            player_data["game_over_action"] = action
            return player_data
        elif player_data["health"] > 0:
            print_pause("You slay the beast, taking a trophy from its jaw.")
            player_data["story_flags"]["lone_wolf"] = True
            player_data["inventory"].append("Corrupted Fang")
    else:
        print_pause("\nYou rig a rope trap. When the beast lunges at Cassia, you hoist it into the canopy!")
        print_pause("You secure the pristine pelt, but Cassia glares at you with pure hatred before vanishing.")
        player_data["story_flags"]["angered_cassia"] = True
        player_data["inventory"].append("Pristine Bear Pelt")
    time.sleep(3)
    print_pause("\nThe trail of corrupted monsters leads directly to a human settlement.")
    print_pause("You hike out of the woods and see the wooden walls of Oakhaven.")
    time.sleep(2)
    return player_data

def mercenary(player_data):
    print_pause("\n" + " ORIGIN: THE MERCENARY ".center(50, "-"))
    print_pause("Your last job went terribly wrong. The client set you up to take the fall.")
    print_pause("You barely escaped the city guard with your life. You remember the client's face...")
    print_pause("Or rather, the lack of one. He wore a featureless Silver Mask.")
    time.sleep(3)
    
    choice = get_choice(
        "You are out of coin and running on fumes. The guards are closing in.",
        ["Steal a horse tied to a nearby post to escape.", "Stand your ground and fight the guards.", "Hide in the plague sewers beneath the city."]
    )
    
    if choice == 1:
        print_pause("\nYou steal the horse, putting miles between you and your pursuers quickly.")
        print_pause("You manage to sell the stolen saddle before ditching the beast.")
        player_data["story_flags"]["horse_thief"] = True
        player_data["gold"] += 40
    elif choice == 2:
        print_pause("\nYou draw steel. It's a bloody, desperate skirmish in the rain.")
        player_data = mechanics.start_combat(player_data, entities.prologue_enemies["Capital Guard"])
        if player_data["health"] <= 0:
            action = mechanics.check_player_death(player_data, "The city guards overwhelm you in the rain. The Silver Mask wins.")
            player_data["game_over_action"] = action
            return player_data
        elif player_data["health"] > 0:
            print_pause("You break through their line, securing a discarded City Guard Breast Plate.")
            player_data["story_flags"]["fought_city_guard"] = True
            player_data["inventory"].append("City Guard Armor")
    else:
        print_pause("\nYou dive into the putrid sewers. The smell is unbearable, and the filth makes you sick.")
        print_pause("However, you stumble across a skeleton clutching a locked lockbox.")
        player_data["story_flags"]["sewer_rat"] = True
        player_data["health"] -= 10
        if player_data["health"] <= 0:
            action = mechanics.check_player_death(player_data, "The plague rot in the sewers takes your life before you can find an exit.")
            player_data["game_over_action"] = action
            return player_data
        player_data["inventory"].append("Mysterious Lockbox")
    time.sleep(3)
    player_data["story_flags"]["betrayed_by_silver_mask"] = True
    print_pause("\nYou need a new contract to get back on your feet and hunt down the Silver Mask.")
    print_pause("You follow rumours of guild work to the rainy streets of Oakhaven.")
    time.sleep(2)
    return player_data

def wretch(player_data):
    print_pause("\n" + " ORIGIN: THE WRETCH ".center(50, "-"))
    print_pause("You have nothing. No memory of your past. Just mud and a scrap of cloth.")
    print_pause("You've been following the road, shivering in the cold.")
    print_pause("A massive man with scarred knuckles walks past you, tossing an apple in his hand.")
    time.sleep(3)
    
    choice = get_choice(
        "Your stomach growls violently.",
        ["Beg him for the apple.", "Try to pickpocket his coin purse.", "Ignore him and scavenge in the mud for roots."]
    )
    
    if choice == 1:
        print_pause("\nThane stops, looks down at you, and tosses you the apple.")
        print_pause("Thane: 'Eat up. The world doesn't get any kinder.'")
        player_data["story_flags"]["pitied_by_thane"] = True
        player_data["health"] += 10
    elif choice == 2:
        print_pause("\nYou reach for his purse. He catches your wrist instantly, twisting it hard.")
        print_pause("Thane kicks you into the ditch. 'Try that again and you lose the hand.'")
        player_data["story_flags"]["scorned_by_thane"] = True
        player_data["health"] -= 15
        if player_data["health"] <= 0:
            action = mechanics.check_player_death(player_data, "Thane's kick shattered your ribs. You bleed out in the freezing mud.")
            player_data["game_over_action"] = action
            return player_data
    else:
        print_pause("\nYou keep your head down, digging through the freezing mud on the roadside.")
        print_pause("Your fingers brush against something hard. A tarnished silver coin and a sharp piece of glass.")
        player_data["story_flags"]["mud_scavenger"] = True
        player_data["gold"] += 10
        player_data["inventory"].append("Glass Shiv")
    time.sleep(3)
    print_pause("\nDesperate for shelter and work, you follow the road until you hit cobblestone.")
    print_pause("The smell of woodsmoke draws you into Oakhaven.")
    time.sleep(2)
    return player_data