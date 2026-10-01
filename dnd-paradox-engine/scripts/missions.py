all_missions = [
# Day 1 Contracts
    {
        "id": "caravan_1",
        "req_day": 1,
        "title": "Guard a Merchant Caravan",
        "reward_gold": 50,
        "loot": "Leather Vambraces",
        "stages": [
            {
                "type": "narrative",
                "text": "Merchant: \"The roads outside Oakhaven haven't been safe in weeks. Keep your eyes open.\"\n\nHe checks his wagon wheels nervously before setting off."
            },
            {
                "type": "combat",
                "text": "Suddenly, a Scout Bandit bursts from the bushes to test your defenses!",
                "enemy_key": "Scout Bandit",
                "pass_text": "You take down the scout before he can signal the others."
            },
            {
                "type": "skill",
                "text": "The merchant's cart gets bogged down in deep mud on the Northern Road. You must free it before the rest of the bandits arrive.",
                "stat": "STR",
                "dc": 12,
                "pass_text": "You heave the heavy wooden cart out of the mud, securing high ground just in time!",
                "fail_text": "You struggle in the mud. The delay allows the bandits to set up a better ambush! You take a glancing arrow.",
                "fail_dmg": 8,
                "fatal_fail": False,
                "stage_loot": "Minor Healing Salve"
            },
            {
                "type": "combat",
                "text": "The Bandit Leader drops from the tree canopy with a rusted shortsword!",
                "enemy_key": "Desperate Bandit",
                "pass_text": "You strike down the leader. The remaining ambushers scatter into the thick woods."
            }
        ]
    },
    {
        "id": "scout_1",
        "req_day": 1,
        "title": "Scout a Goblin Encampment",
        "reward_gold": 40,
        "loot": "Goblin Dagger",
        "stages": [
            {
                "type": "narrative",
                "text": "Captain Thane: \"Just scout their numbers. Don't try to be a hero.\"\n\nHe hands you a map marked with red charcoal."
            },
            {
                "type": "skill",
                "text": "You reach the perimeter of the goblin camp at dusk. Slip past the outer sentries unnoticed.",
                "stat": "AGI",
                "dc": 13,
                "pass_text": "You move like a shadow, creeping past the sleeping sentries into the main encampment.",
                "fail_text": "CRACK! A dried branch snaps underfoot. Sentries screech and raise the alarm!",
                "fail_dmg": 10,
                "fatal_fail": True
            },
            {
                "type": "combat",
                "text": "A wandering Goblin Grunt stumbles directly into your path! Silence him quickly!",
                "enemy_key": "Goblin Grunt",
                "pass_text": "You quickly dispatch the goblin and drag him into the bushes."
            },
            {
                "type": "skill",
                "text": "Inside the chieftain's tent, you find crude maps sketched on animal hides. Memorise their attack routes.",
                "stat": "INT",
                "dc": 12,
                "pass_text": "You commit the war plans to memory and snag a pouch of shiny coins from the table.",
                "fail_text": "The crude symbols make no sense. You waste time trying to translate them and get grazed by a spear as you flee.",
                "fail_dmg": 6,
                "fatal_fail": False,
                "stage_loot": "Pouch of Gold Coins"
            },
            {
                "type": "combat",
                "text": "As you try to leave the tent, a Dire Wolf Sentry blocks your path!",
                "enemy_key": "Rabid Wolf",
                "pass_text": "You defeat the beast and vanish into the night before the camp rouses."
            }
        ]
    },
    {
        "id": "runes_1",
        "req_day": 1,
        "title": "Decipher Unstable Runes",
        "reward_gold": 55,
        "loot": "Minor Mana Crystal",
        "stages": [
            {
                "type": "narrative",
                "text": "Scholar Vane: \"Fascinating... but volatile. Carefully decipher the dialect.\"\n\nHe paces anxiously around a glowing monolith unearthed in the quarry."
            },
            {
                "type": "skill",
                "text": "The magical runes are pulsing rapidly. Translate the warnings before they discharge.",
                "stat": "INT",
                "dc": 14,
                "pass_text": "You successfully translate the ancient warnings.",
                "fail_text": "The translation is wrong! A minor shockwave blasts you backward.",
                "fail_dmg": 8,
                "fatal_fail": False,
                "stage_loot": "Glowing Rune Dust"
            },
            {
                "type": "combat",
                "text": "The stone spits out a localised Arcane Anomaly made of pure crackling energy!",
                "enemy_key": "Arcane Anomaly",
                "pass_text": "You shatter the anomaly, leaving the stone vulnerable to counter spells."
            },
            {
                "type": "skill",
                "text": "Speak the counter spell with perfect pronunciation to soothe the stone.",
                "stat": "CHA",
                "dc": 13,
                "pass_text": "Your voice resonates with the stone. The glowing runes fade to a dull, safe grey.",
                "fail_text": "Your voice wavers. The runes violently overload, blasting you with raw arcane energy!",
                "fail_dmg": 15,
                "fatal_fail": True
            }
        ]
    },
    {
        "id": "talk_1",
        "req_day": 1,
        "title": "Negotiate a Hostage Release",
        "reward_gold": 60,
        "loot": "Silver Ring",
        "stages": [
            {
                "type": "narrative",
                "text": "Gang Leader: \"One step closer and he bleeds!\"\n\nInside a damp warehouse, he holds a blade against a bound hostage."
            },
            {
                "type": "combat",
                "text": "A Gang Thug rushes you to keep you away from the leader!",
                "enemy_key": "Desperate Bandit",
                "pass_text": "You knock the thug out cold, forcing the leader to pay attention to you."
            },
            {
                "type": "skill",
                "text": "You attempt to open dialogue and calm the leader down.",
                "stat": "CHA",
                "dc": 13,
                "pass_text": "You talk down the gang leader. He lowers his weapon slightly.",
                "fail_text": "You anger the gang leader. He throws a heavy iron goblet at your forehead!",
                "fail_dmg": 4,
                "fatal_fail": False,
                "stage_loot": "Bandage"
            },
            {
                "type": "skill",
                "text": "Tension spikes. Attempt one final appeal to reason before blades are drawn.",
                "stat": "CHA",
                "dc": 15,
                "pass_text": "Your calm demeanor disarms the gang long enough for the guards to surround them.",
                "fail_text": "The gang attacks! You fight off the attacker taking a deep slash before guards breach the room.",
                "fail_dmg": 18,
                "fatal_fail": True
            }
        ]
    },

# Day 2 Contracts
    {
        "id": "vermin_2",
        "req_day": 2,
        "title": "Clear the Tavern Cellar",
        "reward_gold": 45,
        "loot": "Thick Leather Belt",
        "stages": [
            {
                "type": "narrative",
                "text": "Barkeep: \"They're massive, I tell you! Nested right behind my best ale kegs.\"\n\nHe hands you a torch and points down into the pitch black cellar."
            },
            {
                "type": "combat",
                "text": "A swarm of normal sised dire rats rushes your ankles as you descend the stairs!",
                "enemy_key": "Giant Sewer Rat",
                "pass_text": "You kick the smaller pests aside and step into the main cellar."
            },
            {
                "type": "skill",
                "text": "Giant dire rats have nested behind heavy beer kegs. Force your way through the wreckage.",
                "stat": "STR",
                "dc": 12,
                "pass_text": "You lift the fallen beams easily, pinning the queen rat in her corner.",
                "fail_text": "A beam falls back onto your leg, crushing your knee before you free yourself.",
                "fail_dmg": 6,
                "fatal_fail": False,
                "stage_loot": "Vintage Tavern Wine"
            },
            {
                "type": "combat",
                "text": "The enraged Brood Matriarch lunges from the dark!",
                "enemy_key": "Giant Sewer Rat",
                "pass_text": "You slay the matriarch, causing the rest of the nest to scatter."
            }
        ]
    },
    {
        "id": "herbs_2",
        "req_day": 2,
        "title": "Gather Midnight Nightshade",
        "reward_gold": 50,
        "loot": "Potent Healing Salve",
        "stages": [
            {
                "type": "narrative",
                "text": "Scholar Vane: \"It only blooms at night. Be careful, the rocks are slick with mist.\"\n\nHe points up toward the dark, jagged cliffs."
            },
            {
                "type": "skill",
                "text": "Scale the wet rock face in the dark to reach the rare herb.",
                "stat": "AGI",
                "dc": 13,
                "pass_text": "You climb with expert precision and locate the glowing flora.",
                "fail_text": "Your hand slips on wet moss! You fall several feet onto jagged rocks.",
                "fail_dmg": 12,
                "fatal_fail": True
            },
            {
                "type": "combat",
                "text": "A massive Cliff Spider drops from an overhang, defending its territory!",
                "enemy_key": "Shadow Hound",
                "pass_text": "You knock the beast off the cliff edge and secure your footing."
            },
            {
                "type": "skill",
                "text": "Carefully extract the delicate stem without puncturing the toxic poison bladders.",
                "stat": "INT",
                "dc": 11,
                "pass_text": "You harvest three pristine stalks intact.",
                "fail_text": "A bladder ruptures! Caustic sap splashes your hands.",
                "fail_dmg": 5,
                "fatal_fail": False,
                "stage_loot": "Nightshade Extract"
            }
        ]
    },

# Day 3 Contracts
    {
        "id": "stranger_3",
        "req_day": 3,
        "title": "Tail the Cloaked Stranger",
        "reward_gold": 70,
        "loot": "Obsidian Shard",
        "stages": [
            {
                "type": "narrative",
                "text": "You spot the mysterious figure leaving strange glyphs on the tavern wall.\nThey pull their hood low and walk briskly into the dark alley."
            },
            {
                "type": "skill",
                "text": "Follow them unseen through the narrow alleys.",
                "stat": "AGI",
                "dc": 14,
                "pass_text": "You shadow the stranger through narrow alleys without raising suspicion.",
                "fail_text": "You knock over a stack of crates! The stranger spins around and hurls a dervish dagger at you.",
                "fail_dmg": 10,
                "fatal_fail": True
            },
            {
                "type": "combat",
                "text": "The stranger whistles, and a Hired Goon steps out of the shadows to block your pursuit!",
                "enemy_key": "Dock Enforcer",
                "pass_text": "You dispatch the goon quickly, keeping the cloaked figure in sight."
            },
            {
                "type": "skill",
                "text": "The stranger drops a sealed letter in a drain. Inspect the magic seal without triggering its trap.",
                "stat": "INT",
                "dc": 13,
                "pass_text": "You safely disarm the ward and read notes mentioning 'An opening on the 14th'.",
                "fail_text": "The ward explodes in a flash of purple flame, scorching your hands!",
                "fail_dmg": 12,
                "fatal_fail": False,
                "stage_loot": "Cipher Note"
            }
        ]
    },
    {
        "id": "escort_3",
        "req_day": 3,
        "title": "Escort Scholar Vane",
        "reward_gold": 65,
        "loot": "Parchment Map",
        "stages": [
            {
                "type": "narrative",
                "text": "Scholar Vane: \"The seismic activity is centered near the western woods. I require your blade to keep me safe.\"\n\nHe checks his instruments with trembling hands."
            },
            {
                "type": "combat",
                "text": "A wild boar, panicked by the tremors, charges directly at Vane!",
                "enemy_key": "Rabid Wolf",
                "pass_text": "You deflect the beast and put it down before it gores the scholar."
            },
            {
                "type": "skill",
                "text": "Reassure him during a sudden, violent earth tremor.",
                "stat": "CHA",
                "dc": 12,
                "pass_text": "You keep the panicking scholar calm and moving forward.",
                "fail_text": "The scholar bolts in terror, forcing you to chase him through thorned brambles.",
                "fail_dmg": 8,
                "fatal_fail": False,
                "stage_loot": "Health Potion"
            },
            {
                "type": "combat",
                "text": "Disturbed by the tremors, a ravenous Rabid Wolf attacks the scholar!",
                "enemy_key": "Rabid Wolf",
                "pass_text": "You kill the wolf and safely guide Vane back to the city gates."
            }
        ]
    },

# Day 4 Contracts
    {
        "id": "cult_4",
        "req_day": 4,
        "title": "Investigate the Abandoned Chapel",
        "reward_gold": 85,
        "loot": "Amulet of Protection",
        "stages": [
            {
                "type": "narrative",
                "text": "Chanting echoes from the ruined chapel outside the town walls.\nPlumes of unnatural black smoke rise high above the steeple."
            },
            {
                "type": "skill",
                "text": "Break down the reinforced oak door blocking your entry.",
                "stat": "STR",
                "dc": 14,
                "pass_text": "With a mighty shoulder breach, you splinter the door off its hinges!",
                "fail_text": "The door holds strong! You bounce off hard, hurting your shoulder badly.",
                "fail_dmg": 10,
                "fatal_fail": False
            },
            {
                "type": "combat",
                "text": "A Cult Zealot rushes the doorway with a heavy mace!",
                "enemy_key": "Cult Initiate",
                "pass_text": "You crush the zealot's defenses and step over his body into the nave."
            },
            {
                "type": "skill",
                "text": "Inside, cultists are performing a ritual around a glowing red rift. Identify the ritual's counter symbol.",
                "stat": "INT",
                "dc": 15,
                "pass_text": "You spot the primary anchor rune and smudge it with your boot, disrupting the spell.",
                "fail_text": "You smudge the wrong rune! Arcane feedback detonates in a shockwave.",
                "fail_dmg": 16,
                "fatal_fail": False,
                "stage_loot": "Cultist Medallion"
            },
            {
                "type": "combat",
                "text": "The Cult Initiate draws a sacrificial dagger and charges you!",
                "enemy_key": "Cult Initiate",
                "pass_text": "You cut down the cultist. On his corpse, you find a token marked with a Silver Mask."
            }
        ]
    },

# Day 5 Contracts
    {
        "id": "smuggler_5",
        "req_day": 5,
        "title": "Intercept Black Market Cargo",
        "reward_gold": 110,
        "loot": "Fine Steel Shortsword",
        "stages": [
            {
                "type": "narrative",
                "text": "Captain Thane: \"Contraband weapons are moving through Warehouse 4. Go in quiet.\"\n\nHe meets you by the docks under cover of thick fog."
            },
            {
                "type": "skill",
                "text": "Pick the lock on the warehouse side door.",
                "stat": "AGI",
                "dc": 15,
                "pass_text": "Click! The heavy lock pops open silently.",
                "fail_text": "Your pick snaps inside the lock! You must kick the door in, alarming the guard inside.",
                "fail_dmg": 8,
                "fatal_fail": False,
                "stage_loot": "Heavy Iron Key"
            },
            {
                "type": "combat",
                "text": "A Smuggler Lookout spots you dropping from the catwalk and draws his blade!",
                "enemy_key": "Desperate Bandit",
                "pass_text": "You dispatch the lookout before he can yell for backup."
            },
            {
                "type": "combat",
                "text": "A heavy Enforcer guards the main crates with a spiked mace!",
                "enemy_key": "Dock Enforcer",
                "pass_text": "You overpower the enforcer and secure the contraband for the town watch."
            }
        ]
    },

# Day 6 Contracts
    {
        "id": "mine_6",
        "req_day": 6,
        "title": "Collapse in the Iron Mines",
        "reward_gold": 100,
        "loot": "Miner's Heavy Boots",
        "stages": [
            {
                "type": "narrative",
                "text": "Desperate screams echo from deep inside Shaft 4.\nThe timber supports are buckling under immense pressure."
            },
            {
                "type": "combat",
                "text": "A territorial Cave Crawler blocks the main access tunnel!",
                "enemy_key": "Giant Sewer Rat",
                "pass_text": "You smash the beast aside and rush deeper into the mine."
            },
            {
                "type": "skill",
                "text": "Hold up a collapsing timber beam to let trapped miners crawl under.",
                "stat": "STR",
                "dc": 15,
                "pass_text": "You hold the immense weight steady until every miner scrambles free.",
                "fail_text": "Your muscles give out! Falling rock fragments pummel your back as you dive clear.",
                "fail_dmg": 14,
                "fatal_fail": False,
                "stage_loot": "Mining Gemstone"
            },
            {
                "type": "skill",
                "text": "Poisonous gas begins leaking from subterranean cracks. Navigate the miners out through memory.",
                "stat": "INT",
                "dc": 14,
                "pass_text": "You recall the layout perfectly and lead them straight to fresh air.",
                "fail_text": "You take a wrong turn into a pocket of gas, coughing up blood before finding the exit.",
                "fail_dmg": 12,
                "fatal_fail": False
            }
        ]
    },
    {
        "id": "beast_6",
        "req_day": 6,
        "title": "Hunt the Shadow Stalker",
        "reward_gold": 120,
        "loot": "Stalker Claw Trinket",
        "stages": [
            {
                "type": "narrative",
                "text": "Farmers report a shadowy beast slaughtering livestock in the misty marshes outside town."
            },
            {
                "type": "skill",
                "text": "Track its blood trail through mist shrouded marshland.",
                "stat": "AGI",
                "dc": 14,
                "pass_text": "You follow the tracks cleanly, closing in on the beast's lair.",
                "fail_text": "You lose the trail and step straight into a hidden mire, getting bitten by water leeches.",
                "fail_dmg": 10,
                "fatal_fail": False,
                "stage_loot": "Antidote Salve"
            },
            {
                "type": "combat",
                "text": "A Lesser Void Hound ambushes you from the thick reeds!",
                "enemy_key": "Rabid Wolf",
                "pass_text": "You put the lesser beast down, but the howling in the distance grows louder."
            },
            {
                "type": "combat",
                "text": "The true Shadow Stalker lunges from the fog with glowing red eyes!",
                "enemy_key": "Shadow Hound",
                "pass_text": "You slay the beast. Its dark blood smells unnaturally like ozone and sulfur."
            }
        ]
    },

# Day 7 Contracts
    {
        "id": "tower_7",
        "req_day": 7,
        "title": "Subdue the Renegade Mage",
        "reward_gold": 140,
        "loot": "Robe of Spellwarding",
        "stages": [
            {
                "type": "narrative",
                "text": "An exiled mage has barricaded himself in the old watchtower, raining magical fire down on anyone who approaches."
            },
            {
                "type": "combat",
                "text": "A Summoned Fire Elemental guards the tower entrance!",
                "enemy_key": "Arcane Anomaly",
                "pass_text": "You dissipate the elemental with a decisive strike and kick open the tower door."
            },
            {
                "type": "skill",
                "text": "Dodge through the burning courtyard to reach the stairs.",
                "stat": "AGI",
                "dc": 15,
                "pass_text": "You tumble between cover, avoiding every blazing projectile.",
                "fail_text": "An explosion catches your flank! Blistering heat scorches your armor.",
                "fail_dmg": 16,
                "fatal_fail": False
            },
            {
                "type": "skill",
                "text": "You reach the top floor. Shout over the arcane thunder to shatter the mage's concentration.",
                "stat": "CHA",
                "dc": 16,
                "pass_text": "Your thunderous command startles the mage, causing his spell to fizzle out!",
                "fail_text": "The mage ignores you and completes a barrier spell, zapping you with static lightning.",
                "fail_dmg": 14,
                "fatal_fail": False,
                "stage_loot": "Scroll of Protection"
            },
            {
                "type": "combat",
                "text": "The Renegade Mage draws his spell blade in desperation!",
                "enemy_key": "Renegade Mage",
                "pass_text": "You defeat the mage and confiscate his research on realm stability."
            }
        ]
    },

# Day 8 Contracts
    {
        "id": "crypt_8",
        "req_day": 8,
        "title": "Purge the Defiled Crypt",
        "reward_gold": 150,
        "loot": "Blessed Voulge",
        "stages": [
            {
                "type": "narrative",
                "text": "The cemetery guards fled after skeletal warriors broke out of the noble crypts. The holy ground is defiled."
            },
            {
                "type": "skill",
                "text": "Pry open the rusted iron gate blocking the inner sanctum.",
                "stat": "STR",
                "dc": 16,
                "pass_text": "With a roar, you force the ancient iron doors open wide.",
                "fail_text": "The iron hinges snap back, pinning your arm against the stone wall.",
                "fail_dmg": 14,
                "fatal_fail": False
            },
            {
                "type": "combat",
                "text": "An Undead Thrall drags itself from a shallow grave to attack!",
                "enemy_key": "Skeleton Knight",
                "pass_text": "You crush the thrall's skull beneath your boot."
            },
            {
                "type": "skill",
                "text": "Ancient necrotic traps line the floor. Identify the safe stone tiles to tread on.",
                "stat": "INT",
                "dc": 15,
                "pass_text": "You spot the trigger runes and cross the chamber without incident.",
                "fail_text": "You step on a pressure plate! Toxic green gas erupts from the walls.",
                "fail_dmg": 18,
                "fatal_fail": True,
                "stage_loot": "Holy Water Flask"
            },
            {
                "type": "combat",
                "text": "An armored Skeleton Knight rises from his sarcophagus!",
                "enemy_key": "Skeleton Knight",
                "pass_text": "You shatter the knight into dust, cleansing the holy crypt."
            }
        ]
    },

# Day 9 Contracts
    {
        "id": "auction_9",
        "req_day": 9,
        "title": "Infiltrate the Masked Auction",
        "reward_gold": 175,
        "loot": "Ring of Deception",
        "stages": [
            {
                "type": "narrative",
                "text": "A secret auction selling stolen magical artifacts is held in a noble's manor. You don a masquerade mask."
            },
            {
                "type": "skill",
                "text": "Blend in with the aristocracy to gain entry.",
                "stat": "CHA",
                "dc": 16,
                "pass_text": "You banter effortlessly with corrupt nobles, gaining entry to the high roller lounge.",
                "fail_text": "Your rough mercenary manners give you away. Guards attempt to forcefully eject you.",
                "fail_dmg": 12,
                "fatal_fail": False,
                "stage_loot": "Noble's Signet Ring"
            },
            {
                "type": "combat",
                "text": "A suspicious Manor Bouncer corners you in the hallway!",
                "enemy_key": "Dock Enforcer",
                "pass_text": "You knock the bouncer unconscious and hide his body in a closet."
            },
            {
                "type": "skill",
                "text": "You spot a client wearing a polished Silver Mask. Steal the ledger from his coat.",
                "stat": "AGI",
                "dc": 16,
                "pass_text": "You lift the ledger unseen. It details shipments of explosives placed under the city gates!",
                "fail_text": "His bodyguard catches your wrist! You take a heavy punch to the jaw before slipping away.",
                "fail_dmg": 15,
                "fatal_fail": True
            }
        ]
    },

# Day 10 Contracts
    {
        "id": "sewer_10",
        "req_day": 10,
        "title": "Terror in the Deep Sewers",
        "reward_gold": 200,
        "loot": "Glimmering Elixir",
        "stages": [
            {
                "type": "narrative",
                "text": "Massive subterranean beasts are weakening the town foundations. You descend into the muck."
            },
            {
                "type": "skill",
                "text": "Swim across a flooded sewer junction.",
                "stat": "STR",
                "dc": 16,
                "pass_text": "You power through the churning current to the far platform.",
                "fail_text": "The current slams you against iron grates repeatedly before you wash ashore.",
                "fail_dmg": 18,
                "fatal_fail": False
            },
            {
                "type": "combat",
                "text": "A caustic Sewer Slime drops from the ceiling pipes!",
                "enemy_key": "Giant Sewer Rat",
                "pass_text": "You slice through the gelatinous mass, splattering it across the stone."
            },
            {
                "type": "skill",
                "text": "The walls are covered in corrupting spores. Synthesise a quick herbal neutraliser from your pouch.",
                "stat": "INT",
                "dc": 16,
                "pass_text": "You mix the compound and ignite it, cleansing the air of toxic fumes.",
                "fail_text": "The mixture fails, and you inhale caustic fungal spores into your lungs.",
                "fail_dmg": 16,
                "fatal_fail": False,
                "stage_loot": "Antidote Salve"
            },
            {
                "type": "combat",
                "text": "A mutated Sewer Abomination bursts from the sludge!",
                "enemy_key": "Sewer Abomination",
                "pass_text": "You slay the creature, stabilising the foundation beneath the main street."
            }
        ]
    },

# Day 11 Contracts
    {
        "id": "thane_11",
        "req_day": 11,
        "title": "Thwart the Gate Plot",
        "reward_gold": 220,
        "loot": "Reinforced Guard Breast Plate",
        "stages": [
            {
                "type": "narrative",
                "text": "An anonymous tip warns of an ambush planned for Guard Captain Thane at the East Gate."
            },
            {
                "type": "skill",
                "text": "Sprint across rooftops to intercept the assassins.",
                "stat": "AGI",
                "dc": 17,
                "pass_text": "You leap across the gap with incredible speed, arriving just in time!",
                "fail_text": "You miscalculate a jump and crash through a glass skylight into an attic.",
                "fail_dmg": 15,
                "fatal_fail": False
            },
            {
                "type": "combat",
                "text": "A Rooftop Sniper fires a bolt at you from the bell tower!",
                "enemy_key": "Desperate Bandit",
                "pass_text": "You close the distance and throw the sniper over the parapet."
            },
            {
                "type": "skill",
                "text": "Warn Captain Thane before the hidden crossbowmen open fire.",
                "stat": "CHA",
                "dc": 16,
                "pass_text": "Thane hears your shout and raises his tower shield just as a volley hits!",
                "fail_text": "He hesitates at your warning. A bolt grazes Thane, and another hits your shoulder.",
                "fail_dmg": 18,
                "fatal_fail": False,
                "stage_loot": "Greater Health Potion"
            },
            {
                "type": "combat",
                "text": "An Elite Assassin drops from the gate archway with twin poison daggers!",
                "enemy_key": "Shadow Assassin",
                "pass_text": "Captain Thane: \"I owe you my life, mercenary.\"\n\nHe gives you a firm nod as you wipe your blade clean."
            }
        ]
    },

# Day 12 Contracts
    {
        "id": "breach_12",
        "req_day": 12,
        "title": "Contain the Outer Rift",
        "reward_gold": 260,
        "loot": "Chrono infused Sharpening Stone",
        "stages": [
            {
                "type": "narrative",
                "text": "A premature rift has opened near the quarry. The sky above it swirls with violent purple energy."
            },
            {
                "type": "skill",
                "text": "Hold the barricade against charging void beasts.",
                "stat": "STR",
                "dc": 17,
                "pass_text": "You brace your body against the barricade, repelling the initial wave.",
                "fail_text": "The barricade splinters violently, sending wood shrapnel into your torso.",
                "fail_dmg": 20,
                "fatal_fail": False
            },
            {
                "type": "combat",
                "text": "A horrifying Void Spawn leaps directly over the barricade!",
                "enemy_key": "Sewer Abomination",
                "pass_text": "You hack the alien monstrosity apart, pushing the line forward."
            },
            {
                "type": "skill",
                "text": "Leap over crumbling chasms as the ground splits open around the rift site.",
                "stat": "AGI",
                "dc": 17,
                "pass_text": "You vault gracefully across the widening fissure.",
                "fail_text": "You barely catch the cliff edge with your fingers, bruising your ribs as you haul up.",
                "fail_dmg": 16,
                "fatal_fail": False,
                "stage_loot": "Void Crystal Shard"
            },
            {
                "type": "skill",
                "text": "Read the rift's containment runes backward to temporarily force it shut.",
                "stat": "INT",
                "dc": 18,
                "pass_text": "The void portal snaps shut with a deafening crack!",
                "fail_text": "Void energy surges through your hands, searing your veins with cold fire.",
                "fail_dmg": 22,
                "fatal_fail": True
            }
        ]
    },

# Day 13 Contracts
    {
        "id": "final_prep_13",
        "req_day": 13,
        "title": "Rally the Town Defenses",
        "reward_gold": 300,
        "loot": "Commander's Banner",
        "stages": [
            {
                "type": "narrative",
                "text": "Panic grips Oakhaven as unnatural storms rage overhead. Tomorrow is the final day."
            },
            {
                "type": "skill",
                "text": "Deliver a rousing speech to the terrified militia.",
                "stat": "CHA",
                "dc": 18,
                "pass_text": "Your impassioned speech turns fear into fierce determination! The militia cheers.",
                "fail_text": "Your words sound hollow in the howling wind. A terrified guardsman drops his spear and flees.",
                "fail_dmg": 0,
                "fatal_fail": False
            },
            {
                "type": "combat",
                "text": "A panicked riot breaks out, and a Deserter attacks you to steal your coin purse!",
                "enemy_key": "Desperate Bandit",
                "pass_text": "You subdue the rioter quickly, restoring order to the plaza."
            },
            {
                "type": "skill",
                "text": "Help the blacksmiths forge emergency iron pikes by hauling heavy anvil steel.",
                "stat": "STR",
                "dc": 17,
                "pass_text": "You work through the night, arming fifty guardsmen with heavy weaponry.",
                "fail_text": "Exhaustion catches up with you. You drop a hot ingot, burning your boots.",
                "fail_dmg": 14,
                "fatal_fail": False,
                "stage_loot": "Greater Health Potion"
            },
            {
                "type": "combat",
                "text": "A Void Vanguard breaks through the sewers hours early!",
                "enemy_key": "Void Vanguard",
                "pass_text": "You crush the vanguard monster.\n\nTomorrow is the 14th day... the day of the breach."
            }
        ]
    }
]