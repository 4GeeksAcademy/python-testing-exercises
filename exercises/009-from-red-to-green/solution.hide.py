def username_problem(name):
    if not isinstance(name, str):
        raise TypeError("the username must be a text")
    if len(name) < 4:
        return "too short"
    if " " in name:
        return "has spaces"
    if name[0].isdigit():
        return "starts with a number"
    return None
