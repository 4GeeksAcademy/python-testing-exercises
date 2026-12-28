# `003` Un test, muchos casos

El precio de la entrada al acuario depende de la edad:

| Edad | Precio |
| ---- | ------ |
| 0 a 3 | `0` |
| 4 a 12 | `5` |
| 13 a 64 | `9` |
| 65 o más | `6` |

Esta tabla tiene seis límites. Seis tests casi iguales son difíciles de leer, así que vas a escribir solo uno.

## 📝 Instrucciones:

1. En `test_tickets.py`, escribe un test con `@pytest.mark.parametrize` que reciba `age` y `price`.

2. Dale al menos seis casos: la última edad de cada grupo y la primera del siguiente.

3. No cambies `app.py`: es correcto. Haz clic en **Test**. Ejecuta tus tests varias veces: una con el `app.py` correcto y las demás con versiones rotas. Tus tests deben notar cada una.

## 📎 Resultado esperado:

Si ejecutas tus tests en la terminal, pasan:

```bash
pytest exercises/003-one-test-many-cases/test_tickets.py
```

```text
6 passed
```

El número depende de cuántos tests escribas.

## 💡 Pistas:

+ `parametrize` ejecuta el mismo test una vez por cada caso:

  ```python
  @pytest.mark.parametrize("text, words", [("good morning", 2), ("hi", 1)])
  def test_count_words(text, words):
      assert count_words(text) == words
  ```

+ Si un caso falla, los demás se ejecutan igual, y la terminal te dice cuál falló.
