def shipping_cost(total):
    if total >= 50:
        return 0
    return 5

if __name__ == "__main__":
    print(shipping_cost(20))
