# `005` A Clean Table

These three functions manage a shopping cart. The cart is a dictionary with the units of each product, for example `{"milk": 2, "bread": 1}`:

| Function | What it does |
| -------- | ------------ |
| `add_product(cart, name, units)` | Adds units. If the product is already there, they are added to the ones it has |
| `remove_product(cart, name)` | Removes the product. If it isn't there, nothing happens |
| `count_units(cart)` | Returns the units of all the products together |

All the tests need a cart with something in it. If they share the same one, the changes of one test break the next one.

## 📝 Instructions:

1. In `test_cart.py`, write a fixture called `cart` that returns `{"milk": 2, "bread": 1}`.

2. Write at least five tests that receive `cart`: add a new product, add units of one that is already there, remove one, remove one that isn't there, and count the units.

3. Don't change `app.py`: it's correct. Click **Test**. It runs your tests several times: once with the correct `app.py`, and then with broken versions. Your tests must notice each one.

## 📎 Expected result:

If you run your tests in the terminal, they pass:

```bash
pytest exercises/005-a-clean-table/test_cart.py
```

```text
5 passed
```

The number depends on how many tests you write.

## 💡 Hints:

+ A fixture prepares what the test needs. `pytest` creates it again for each test that asks for it by its name:

  ```python
  @pytest.fixture
  def playlist():
      return ["Imagine", "Yesterday"]


  def test_playlist_has_two_songs(playlist):
      assert len(playlist) == 2
  ```

+ After removing a product, check the complete cart, so you also know that the others are still there.
