import json, os #os for checking if files exist.


LEADERBOARD_FILE = "leaderboard.json"
SETTINGS_FILE = "settings.json"

DEFAULT_SETTINGS = {"sound": True, "car_color": "default", "difficulty": "normal"}
#A dictionary of settings used when no settings file exists yet.
def load_settings(): #function to read settings
    if os.path.exists(SETTINGS_FILE):
        with open(SETTINGS_FILE) as f:
            return json.load(f)
    return DEFAULT_SETTINGS.copy()

def save_settings(s): #function to write settings to disk.
    with open(SETTINGS_FILE, "w") as f:
        json.dump(s, f, indent=2)

def load_leaderboard(): #function to read all saved scores.
    if os.path.exists(LEADERBOARD_FILE):
        with open(LEADERBOARD_FILE) as f:
            return json.load(f) #returns the list of score entries.
    return []

def save_score(name, score, distance): #function to add a new score entry
    lb = load_leaderboard() #Loads the existing leaderboard list
    lb.append({"name": name, "score": score, "distance": int(distance)}) #Adds the new entry as a dictionary
    lb.sort(key=lambda x: x["score"], reverse=True) #lambda tells to compare entries by their "score" field.
    lb = lb[:10]
    with open(LEADERBOARD_FILE, "w") as f:
        json.dump(lb, f, indent=2)