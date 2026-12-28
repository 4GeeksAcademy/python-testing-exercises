# `009` De rojo a verde

Un juego necesita comprobar los nombres de usuario de sus jugadores. Esta vez, los tests llegaron primero: alguien dejó escrito en `test_username.py` cómo debe funcionar la función, y no hay ninguna otra descripción.

Ahora están todos en rojo. Tu trabajo es ponerlos en verde, **de uno en uno**.

## 📝 Instrucciones:

1. Lee `test_username.py`. Cada nombre te cuenta una regla.

2. Ejecuta los tests en la terminal y detente en el primero que falle:

   ```bash
   pytest -x exercises/009-from-red-to-green/test_username.py
   ```

3. En `app.py`, escribe el mínimo código que haga pasar ese test. Ejecútalos otra vez y repite con el siguiente.

4. Cuando estén todos en verde, mejora tu código sin cambiar lo que hace. Si rompes algo, lo sabrás en un segundo.

5. No cambies `test_username.py`. Haz clic en **Test**: también comprueba las mismas reglas con otros nombres.

## 📎 Resultado esperado:

```text
10 passed
```

## 💡 Pistas:

+ El orden de las reglas importa. `test_first_problem_wins` te dice por qué.

+ `isinstance(name, str)` te dice si un valor es un texto, y `text[0].isdigit()` si empieza por un número.
