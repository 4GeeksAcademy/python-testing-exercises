def add_product(cart, name, units):
    cart[name] = cart.get(name, 0) + units


def remove_product(cart, name):
    if name in cart:
        del cart[name]


def count_units(cart):
    return sum(cart.values())

if __name__ == "__main__":
    cart = {"milk": 2, "bread": 1}
    add_product(cart, "milk", 3)
    print(cart, count_units(cart))
