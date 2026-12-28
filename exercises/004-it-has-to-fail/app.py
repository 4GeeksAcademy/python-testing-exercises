def split_bill(total, people):
    if people < 1:
        raise ValueError("there must be at least one person")
    if total < 0:
        raise ValueError("the total cannot be negative")
    return total / people

if __name__ == "__main__":
    print(split_bill(50, 4))
