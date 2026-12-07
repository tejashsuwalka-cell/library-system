"""File handling: save and load library data as JSON."""
import json
import os


def save_data(path, data):
    tmp = path + ".tmp"
    try:
        with open(tmp, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)
        os.replace(tmp, path)
    except OSError as e:
        print(f"Could not save data: {e}")


def load_data(path):
    empty = {"books": [], "members": [], "loans": []}
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return empty
    except json.JSONDecodeError:
        print("Data file is corrupt; starting fresh.")
        return empty


def append_log(path, line):
    with open(path, "a", encoding="utf-8") as f:
        f.write(line + "\n")
