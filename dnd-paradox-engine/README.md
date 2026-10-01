# Vanguard Paradox Engine: A Python Text RPG


## Overview
This project is a fully playable, backend driven text RPG that expands upon the lore and mechanics of my previous project, the *Guild Dispatch Engine*. Instead of managing the guild from afar, this engine puts the player directly into the boots of a rookie adventurer on the ground. The game features a 14 day time loop, dynamic character creation, D&D inspired combat math, inventory management, and a branching narrative finale. All game states and inventory mutations are tracked via a central state and persisted locally using JSON data engineering.

## Objectives
* Build a persistent, mutable control flow engine (`player_data` dictionary) that successfully routes the player between various town locations and menus without breaking the application loop.
* Implement a D&D style combat engine that calculates dynamic damage using base stats, weapon scaling (STR/AGI/INT), armor reduction, and randomised dice rolls.
* Create a dynamic economy where shopkeepers read the player's inventory, update their stock based on the current in game day, and prevent infinite buying/selling loops.
* Design a branching, stat dependent narrative finale where the player's previous choices, saved allies (e.g. Captain Thane, Cassia), and specific character stats determine the ending.

## Technical Stack

| Purpose | Technology |
| :--- | :--- |
| **Language** | Python 3 |
| **Data Storage** | JSON |
| **Environment** | Standard Terminal / Command Line |
| **Core Concepts** | State Machine Routing, Dictionary Mutation, RNG Math Engines, Data Persistence |

## Data Architecture & State Management
The system relies on a single, heavily mutated Python dictionary (`player_data`) passed by reference across all modules, tracking everything from raw stats to granular story flags.
* `save_manager.py`: Handles data persistence by writing the current state of `player_data` to a unique `[CharacterName].json` file in the /data/ directory.
* Dynamic Story Flags: The dictionary stores a nested `story_flags` object that remembers choices made in the prologue (e.g. betraying an NPC, saving a guard) which dynamically alter vendor dialogue and the final siege outcomes.

## System Workflow
**1. Initialisation & Profiling (`main.py` & `creator.py`)**
* The user creates a character, allocates bonus stats (STR, AGI, INT, CHA), and is routed to a unique narrative prologue based on their chosen class.
* The initial game state is generated and written to a JSON save file.

**2. The Hub (`game.py`)**
* The core game loop acts as a traffic cop. Depending on the `player_data["location"]` string, the engine routes the player to the Guild, various merchants, or the Inn, keeping the player trapped in safe, modular loops until they choose to travel.

**3. Contracts & Combat (`missions.py` & `mechanics.py`)**
* Players take contracts from the Dispatch Board, triggering multi stage arrays of narrative events, stat based skill checks, and combat encounters.
* Combat relies on `mechanics.py` to compare player equipment, calculate scaling bonuses, process dice rolls, and deduct HP. Surviving a contract advances the in game calendar by one day.

**4. The Time Loop Finale (`story.py`)**
* Once the player reaches Day 14, the hub automatically intercepts their location and triggers the Dungeon Break event.
* The script calculates an `effective_power` score based on stats, health, and living allies. Failing the finale triggers a "Time Loop," reloading the player's save data to try again, while success writes a permanent clear state to their JSON profile.

## Repository Structure

dnd-paradox-engine/

├── data/

├── scripts/

│   ├── creator.py

│   ├── entities.py

│   ├── game.py

│   ├── items.py

│   ├── mechanics.py

│   ├── menus.py

│   ├── missions.py

│   ├── prologues.py

│   ├── save_manager.py

│   ├── story.py

│   └── vendors.py

├── main.py

└── README.md
