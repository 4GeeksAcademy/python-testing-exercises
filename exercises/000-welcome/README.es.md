# `000` Te damos la bienvenida a Testing en Python

¡Nos entusiasma mucho tenerte aquí! 🎉

Hasta ahora hacías clic en **Test** y los tests de otra persona comprobaban tu código. En este LearnPack es al revés: el código ya está escrito y **los tests los escribes tú**.

## ¿Qué vas a practicar?

| Ejercicios | Qué practicas |
| ---------- | ------------- |
| `001-002` | Escribir un test y elegir los valores donde se esconden los bugs |
| `003-004` | `parametrize` y errores que deben ocurrir |
| `005-006` | Fixtures y archivos que no dejan rastro |
| `007-008` | Sustituir un servicio y probar código asíncrono |
| `009` | Escribir el código a partir de los tests |
| `010` | Una suite completa, contra diez bugs |

## Cómo trabajar cada ejercicio

1. Lee las instrucciones y `app.py`. El código es correcto, así que no lo cambies.
2. Escribe tus tests en `test_<tema>.py`.
3. Ejecútalos en la terminal, por ejemplo:

   ```bash
   pytest exercises/001-your-first-test/test_minutes.py
   ```

4. Haz clic en **Test** y repite hasta que todo pase.

## ¿Quién prueba los tests?

Un test que siempre pasa no sirve de nada. Por eso **Test** hace dos cosas:

- Ejecuta tus tests con el código correcto. Deben **pasar**.
- Los ejecuta otra vez con versiones rotas del código. Deben **fallar**.

Si tus tests no notan un bug, verás una pista como esta:

```text
1 of 4 bugs not caught. Look at: the limit itself
```

> No abras `mutants.hide.py` antes de terminar: contiene los bugs.

Escribe tú el código. Puedes usar la IA para hacer consultas y para avanzar cuando te atasques, pero no le pidas que escriba los tests por ti. Solo necesitas lo que ya aprendiste: funciones, listas, diccionarios, archivos, `raise` y `async`.

Haz clic en **Next →** en la esquina superior derecha cuando quieras empezar.
