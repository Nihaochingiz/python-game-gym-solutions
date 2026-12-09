def check_overtime(classifier):
    for home, away, expected in ((0, 0, True), (2, 2, True), (2, 1, False), (1, 2, False)):
        try:
            result = classifier(home, away)
        except Exception:
            return False
        if result is not expected:
            return False
    return True