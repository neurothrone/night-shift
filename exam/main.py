import csv
import json
from pathlib import Path

from checks import is_broken, is_stolen, is_night


def main():
    path = Path(__file__)
    DATA = path.parent / "data"

    with open(DATA / "fridge.csv") as file:
        logs = list(csv.DictReader(file))

    with open(DATA / "rules.json") as file:
        rules = json.load(file)

    for log in logs:
        if is_broken(log):
            print(f"{log['user']} is broken")
            continue

        if is_stolen(log):
            print(f"{log['user']} stole {log['owner']}'s food!")

        if is_night(log, rules):
            print(f"{log['time']} {log['user']} {log['food']} {log['owner']}")


if __name__ == "__main__":
    main()
    