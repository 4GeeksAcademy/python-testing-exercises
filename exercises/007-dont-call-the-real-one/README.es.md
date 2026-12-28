# `007` No llames al de verdad

`what_to_take(city)` pregunta la temperatura a un servicio del tiempo y te da un consejo:

| Temperatura | Consejo |
| ----------- | ------- |
| Menos de 10 | `Take a coat` |
| 10 a 29 | `Enjoy the day` |
| 30 o más | `Take water` |
| El servicio lanza `ConnectionError` | `No data` |

El servicio real es lento, cobra por cada llamada y da una temperatura distinta cada día. No puedes hacer tests con él.

## 📝 Instrucciones:

1. Haz clic en **Run** varias veces. La respuesta cambia.

2. En `test_weather.py`, sustituye `get_temperature` con `patch` y prueba las cuatro filas de la tabla, con sus límites.

3. Comprueba que el servicio recibe la ciudad por la que preguntaste y que se llama **una sola vez**.

4. Ninguno de tus tests puede llamar al servicio real.

5. No cambies `app.py`: es correcto. Haz clic en **Test**. Ejecuta tus tests varias veces: una con el `app.py` correcto y las demás con versiones rotas. Tus tests deben notar cada una.

## 📎 Resultado esperado:

Si ejecutas tus tests en la terminal, pasan:

```bash
pytest exercises/007-dont-call-the-real-one/test_weather.py
```

```text
6 passed
```

El número depende de cuántos tests escribas.

## 💡 Pistas:

+ `patch` cambia una función por una falsa, solo dentro del `with`:

  ```python
  def test_greeting():
      with patch("app.get_name", return_value="Ana") as fake:
          assert greeting(7) == "Hello, Ana"
      fake.assert_called_once_with(7)
  ```

+ El nombre en `patch` es `app.` y la función, porque `app.py` es el archivo que la usa.

+ Con `side_effect=ConnectionError`, la función falsa lanza ese error en lugar de retornar algo.
