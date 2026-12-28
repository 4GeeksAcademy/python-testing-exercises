# `008` Las tiendas lentas

`compare_prices(shops, ask_price)` pregunta un precio a varias tiendas a la vez y retorna un diccionario con las respuestas. Si una tienda lanza `TimeoutError`, su precio es `None` y las demás no se pierden:

```python
{"North": 12, "South": None, "Center": 9}
```

La función recibe `ask_price` como parámetro. Eso la hace fácil de probar: en tus tests, le pasas una corrutina que responde lo que tú quieras.

## 📝 Instrucciones:

1. En `test_prices.py`, escribe una corrutina que ocupe el lugar de las tiendas reales. Debe dar un precio distinto a cada una y lanzar `TimeoutError` con una de ellas.

2. Escribe al menos tres tests asíncronos: todas las tiendas responden, una de ellas no, y no hay tiendas.

3. No cambies `app.py`: es correcto. Haz clic en **Test**. Ejecuta tus tests varias veces: una con el `app.py` correcto y las demás con versiones rotas. Tus tests deben notar cada una.

## 📎 Resultado esperado:

Si ejecutas tus tests en la terminal, pasan:

```bash
pytest exercises/008-the-slow-shops/test_prices.py
```

```text
3 passed
```

El número depende de cuántos tests escribas.

## 💡 Pistas:

+ Un test asíncrono necesita `async def`, `await` y esta marca:

  ```python
  @pytest.mark.asyncio
  async def test_get_name():
      assert await get_name(7) == "Ana"
  ```

+ Compara el diccionario completo. Si compruebas una sola tienda, no notarás lo que pasa con las demás.
