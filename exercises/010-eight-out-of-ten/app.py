import math


def parking_fee(minutes, lost_ticket=False):
    if minutes < 0:
        raise ValueError("minutes cannot be negative")
    if lost_ticket:
        return 20
    if minutes <= 30:
        return 0
    hours = math.ceil(minutes / 60)
    return min(hours * 2, 15)

if __name__ == "__main__":
    print(parking_fee(90))
