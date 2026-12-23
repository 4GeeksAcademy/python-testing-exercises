# `012` Dos días de evento

Un evento dura dos días, viernes y sábado. La entrada te da una lista de nombres de cada día, y algunas personas pasaron por la puerta más de una vez.

Un **set** no tiene elementos repetidos y se puede comparar con otro set:

| Operación | Resultado |
| --------- | --------- |
| `a & b` | elementos que están en los dos |
| `a - b` | elementos que están en `a` pero no en `b` |
| `a \| b` | elementos que están en cualquiera de los dos |

## 📝 Instrucciones:

Completa las tres funciones. Cada una recibe dos **listas** y retorna un **set**.

1. `both_days(friday, saturday)`: personas que fueron los dos días.

2. `only_friday(friday, saturday)`: personas que fueron el viernes pero no el sábado.

3. `everyone(friday, saturday)`: personas que fueron al menos un día.

## 📎 Ejemplo:

```py
friday = ["Ana", "Luis", "Ana", "Eva"]
saturday = ["Eva", "Tom"]

both_days(friday, saturday)  # {'Eva'}
only_friday(friday, saturday)  # {'Ana', 'Luis'}
everyone(friday, saturday)  # {'Ana', 'Luis', 'Eva', 'Tom'}
```

## 💡 Pistas:

+ `set(["Ana", "Ana"])` convierte una lista en un set: `{'Ana'}`.

+ Un set no tiene orden, así que los nombres pueden imprimirse en un orden distinto cada vez. Es correcto.
