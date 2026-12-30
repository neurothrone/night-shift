from checks import is_broken, is_stolen, is_night

assert is_stolen({"user": "wilson", "owner": "greta"}) == True
assert is_stolen({"user": "fluffy", "owner": "sven"}) == True

assert is_broken({"user": "wilson", "owner": "greta"}) == False
assert is_broken({"user": "wilson", "owner": None}) == True

rules = {
    "night_starts": "22:00",
    "night_ends": "05:00"
}

assert is_night({"time": "22:00"}, rules) == False
assert is_night({"time": "21:59"}, rules) == False
assert is_night({"time": "22:30"}, rules) == True

assert is_night({"time": "05:00"}, rules) == False
assert is_night({"time": "04:59"}, rules) == True
assert is_night({"time": "12:00"}, rules) == False

print("All tests passed! We are so good at this 🤪")
