"""Broken versions of app.py. Your tests should notice each one."""

MUTANTS = [
    (
        "adding a new product",
        '''\
def add_product(cart, name, units):
    if name in cart:
        cart[name] += units


def remove_product(cart, name):
    if name in cart:
        del cart[name]


def count_units(cart):
    return sum(cart.values())
''',
    ),
    (
        "adding units of a product that is already there",
        '''\
def add_product(cart, name, units):
    cart[name] = units


def remove_product(cart, name):
    if name in cart:
        del cart[name]


def count_units(cart):
    return sum(cart.values())
''',
    ),
    (
        "removing a product",
        '''\
def add_product(cart, name, units):
    cart[name] = cart.get(name, 0) + units


def remove_product(cart, name):
    if name in cart:
        cart[name] = 0


def count_units(cart):
    return sum(cart.values())
''',
    ),
    (
        "the products that stay after removing one",
        '''\
def add_product(cart, name, units):
    cart[name] = cart.get(name, 0) + units


def remove_product(cart, name):
    if name in cart:
        cart.clear()


def count_units(cart):
    return sum(cart.values())
''',
    ),
    (
        "removing a product that isn't there",
        '''\
def add_product(cart, name, units):
    cart[name] = cart.get(name, 0) + units


def remove_product(cart, name):
    if True:
        del cart[name]


def count_units(cart):
    return sum(cart.values())
''',
    ),
    (
        "counting the units",
        '''\
def add_product(cart, name, units):
    cart[name] = cart.get(name, 0) + units


def remove_product(cart, name):
    if name in cart:
        del cart[name]


def count_units(cart):
    return len(cart)
''',
    ),
]
