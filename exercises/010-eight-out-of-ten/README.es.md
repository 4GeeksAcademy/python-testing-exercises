# `010` Ocho de diez

Un aparcamiento te confía la función más importante de su negocio. Estas son sus reglas:

- Los primeros 30 minutos son gratis, con el minuto 30 incluido.
- Después, cada hora cuesta 2 y se paga desde el primer minuto. Una hora empezada se paga completa.
- Nadie paga más de 15.
- Un ticket perdido cuesta siempre 20, aunque hayan pasado cinco minutos.
- Un número negativo de minutos lanza `ValueError`.

| Llamada | Resultado |
| ------- | --------- |
| `parking_fee(25)` | `0` |
| `parking_fee(45)` | `2` |
| `parking_fee(90)` | `4` |
| `parking_fee(1000)` | `15` |
| `parking_fee(90, lost_ticket=True)` | `20` |

Hemos roto la función de **diez** formas distintas. ¿Cuántas detectarán tus tests?

## 📝 Instrucciones:

1. Antes de escribir ningún test, haz una lista de los valores que comprobarías en cada regla.

2. Escribe tus tests en `test_parking.py`. Necesitas detectar al menos **ocho** de los diez bugs.

3. Si se te escapa alguno, lee las pistas en el resultado de los tests. ¿Consigues los diez?

4. No cambies `app.py`: es correcto. Haz clic en **Test**. Ejecuta tus tests varias veces: una con el `app.py` correcto y las demás con versiones rotas.

## 📎 Resultado esperado:

Si ejecutas tus tests en la terminal, pasan:

```bash
pytest exercises/010-eight-out-of-ten/test_parking.py
```

```text
12 passed
```

El número depende de cuántos tests escribas.

## 💡 Pistas:

+ La tabla te muestra casos normales. Los bugs están en los límites: ¿qué pasa a los 30, 31, 60 y 61 minutos?

+ Los dos ejemplos de estancia larga y ticket perdido no bastan. ¿Cuál es la estancia más corta que llega a 15?
