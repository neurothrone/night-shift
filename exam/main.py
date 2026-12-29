import csv
import json
from pathlib import Path

path = Path(__file__)
DATA = path.parent / "data"

#file = open(DATA, "rt", encoding="utf-8")
#rows = list(csv.DictReader(file))
#file.close()

with open(DATA / "fridge.csv") as file:
    logs = list(csv.DictReader(file))

with open(DATA / "rules.json") as file:
    rules = json.load(file)


def is_stolen(log):
    return log["user"] != log["owner"]


def is_night(log, rules):
    return log["time"] > rules["night_starts"] or log["time"] < rules["night_ends"]

# SOme new supeer charge, I can't spell anymore

for log in logs:
    if is_stolen(log):
        print(f"{log['user']} stole {log['owner']}'s food!")

    if is_night(log, rules):
        print(f"{log['time']} {log['user']} {log['food']} {log['owner']}")
