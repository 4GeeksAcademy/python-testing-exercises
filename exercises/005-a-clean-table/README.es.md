# `005` Mesa limpia

Estas tres funciones gestionan un carrito de la compra. El carrito es un diccionario con las unidades de cada producto, por ejemplo `{"milk": 2, "bread": 1}`:

| Función | Qué hace |
| ------- | -------- |
| `add_product(cart, name, units)` | Añade unidades. Si el producto ya está, se suman a las que tiene |
| `remove_product(cart, name)` | Quita el producto. Si no está, no pasa nada |
| `count_units(cart)` | Retorna las unidades de todos los productos juntos |

Todos los tests necesitan un carrito con algo dentro. Si comparten el mismo, los cambios de un test estropean el siguiente.

## 📝 Instrucciones:

1. En `test_cart.py`, escribe una fixture llamada `cart` que retorne `{"milk": 2, "bread": 1}`.

2. Escribe al menos cinco tests que reciban `cart`: añadir un producto nuevo, añadir unidades de uno que ya está, quitar uno, quitar uno que no está y contar las unidades.

3. No cambies `app.py`: es correcto. Haz clic en **Test**. Ejecuta tus tests varias veces: una con el `app.py` correcto y las demás con versiones rotas. Tus tests deben notar cada una.

## 📎 Resultado esperado:

Si ejecutas tus tests en la terminal, pasan:

```bash
pytest exercises/005-a-clean-table/test_cart.py
```

```text
5 passed
```

El número depende de cuántos tests escribas.

## 💡 Pistas:

+ Una fixture prepara lo que el test necesita. `pytest` la crea de nuevo para cada test que la pide por su nombre:

  ```python
  @pytest.fixture
  def playlist():
      return ["Imagine", "Yesterday"]


  def test_playlist_has_two_songs(playlist):
      assert len(playlist) == 2
  ```

+ Después de quitar un producto, comprueba el carrito completo: así también sabes que los demás siguen ahí.
