def buy_plan(balance, rifle, armor):
    if balance >= rifle + armor:
        return "full"
    elif balance >= rifle:
        return "rifle"
    else:
        return "eco"
