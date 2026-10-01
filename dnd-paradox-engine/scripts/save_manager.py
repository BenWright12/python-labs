import json
import os

base_dir = os.path.dirname(os.path.dirname(__file__))

# Profile creation
def create_new_profile(player_name):
    profile = {
        "name": player_name,
        "day": 1,
        "location": "Oakhaven",
        "class": "None",
        "stats": {"STR": 0, "AGI": 0, "INT": 0, "CHA": 0},
        "health": 0,
        "max_health": 0,
        "weapon": "None",
        "equipped_damage": 0,
        "armor": "None",
        "equipped_defence": 0,
        "inventory": [],
        "bought_items": [],
        "gold": 0,
        "story_flags": {}
    }
    return profile

# Save game function
def save_game(profile_data):
    player_name = profile_data["name"]
    os.makedirs(os.path.join(base_dir, "data"), exist_ok=True)
    save_file = os.path.join(base_dir, "data", f"{player_name}.json")
    with open(save_file, "w") as file:
        json.dump(profile_data, file, indent=4)

# Retrieve saved files
def get_available_saves():
    files = os.listdir(os.path.join(base_dir, "data"))
    save_names = []
    for file in files:
        if file.endswith(".json"):
            clean_name = file[:-5]
            save_names.append(clean_name)
    return save_names

# Checking if save exists
def save_exists(player_name):
    available_saves = get_available_saves()
    existing_saves_lower = [name.lower() for name in available_saves]
    return player_name.lower() in existing_saves_lower

# Loading selected save
def load_game(player_name):
    save_file = os.path.join(base_dir, "data", f"{player_name}.json")
    with open(save_file, "r") as file:
        loaded_profile = json.load(file)
        return loaded_profile