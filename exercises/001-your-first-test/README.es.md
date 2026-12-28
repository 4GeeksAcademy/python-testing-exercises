# `001` Tu primer test

Un cine muestra la duración de cada película en minutos. La función ya funciona. ¿Cómo sabrías mañana, después de que alguien la cambie, que sigue funcionando?

Hasta ahora, los tests de estos ejercicios ya venían escritos. En este set **los escribes tú**.

| Película | `total_minutes(hours, minutes)` retorna |
| -------- | --------------------------------------- |
| 2 horas y 15 minutos | `135` |
| 0 horas y 45 minutos | `45` |

## 📝 Instrucciones:

1. Abre `test_minutes.py` y escribe dos tests, uno por cada fila de la tabla.

2. Ponle a cada test un nombre que diga qué comprueba, por ejemplo `test_movie_under_one_hour`.

3. No cambies `app.py`: es correcto. Haz clic en **Test**. Ejecuta tus tests varias veces: una con el `app.py` correcto y las demás con versiones rotas. Tus tests deben notar cada una.

## 📎 Resultado esperado:

Si ejecutas tus tests en la terminal, pasan:

```bash
pytest exercises/001-your-first-test/test_minutes.py
```

```text
2 passed
```

El número depende de cuántos tests escribas.

## 💡 Pistas:

+ Un test es una función que empieza por `test_` y tiene un `assert`:

  ```python
  def test_two_words():
      assert count_words("good morning") == 2
  ```

+ Escribe el resultado que esperas como un número. Si lo calculas con la misma fórmula que la función, el test repetirá sus errores.
