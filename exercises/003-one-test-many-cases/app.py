def ticket_price(age):
    if age <= 3:
        return 0
    if age <= 12:
        return 5
    if age <= 64:
        return 9
    return 6

if __name__ == "__main__":
    print(ticket_price(30))
