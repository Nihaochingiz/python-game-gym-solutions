def outcome(home, away):
    if home == away:
        return "draw"
    elif home > away:
        return "win"
    else:
        return "loss"