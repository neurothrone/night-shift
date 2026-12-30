def is_broken(log):
    return log.get("owner", None) is None


def is_stolen(log):
    return log["user"] != log["owner"]


def is_night(log, rules):
    return log["time"] > rules["night_starts"] or log["time"] < rules["night_ends"]
