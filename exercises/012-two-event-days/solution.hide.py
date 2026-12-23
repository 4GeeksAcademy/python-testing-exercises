def both_days(friday, saturday):
    return set(friday) & set(saturday)


def only_friday(friday, saturday):
    return set(friday) - set(saturday)


def everyone(friday, saturday):
    return set(friday) | set(saturday)


friday = ["Ana", "Luis", "Ana", "Eva"]
saturday = ["Eva", "Tom"]

print(both_days(friday, saturday))
print(only_friday(friday, saturday))
print(everyone(friday, saturday))
