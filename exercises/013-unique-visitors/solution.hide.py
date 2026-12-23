def count_unique(visitors):
    return len(set(visitors))


def first_visits(visitors):
    seen = set()
    result = []
    for name in visitors:
        if name not in seen:
            seen.add(name)
            result.append(name)
    return result


visitors = ["Luis", "Ana", "Luis", "Eva", "Ana"]
print(count_unique(visitors))
print(first_visits(visitors))
