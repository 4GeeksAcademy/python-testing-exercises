from app import shipping_cost


def test_small_order_pays_shipping():
    assert shipping_cost(20) == 5


def test_big_order_is_free():
    assert shipping_cost(200) == 0


def test_exact_limit_is_free():
    assert shipping_cost(50) == 0


def test_one_cent_below_the_limit_pays():
    assert shipping_cost(49.99) == 5
