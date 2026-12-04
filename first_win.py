def first_win(rounds):
    for i, val in enumerate(rounds, start=1):
        if val == "W":
           return i