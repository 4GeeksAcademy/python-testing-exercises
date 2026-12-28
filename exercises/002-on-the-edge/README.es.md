# `002` En el límite

Una tienda online tiene una regla sencilla: el envío cuesta 5, y es gratis para pedidos de **50 o más**.

La mayoría de los bugs no se esconden en el medio, con un pedido de 20 o de 200. Se esconden en el límite.

## 📝 Instrucciones:

1. En `test_shipping.py`, escribe un test para cada uno de estos pedidos: uno pequeño, uno grande, uno de exactamente 50 y uno de un solo céntimo menos que 50.

2. No cambies `app.py`: es correcto. Haz clic en **Test**. Ejecuta tus tests varias veces: una con el `app.py` correcto y las demás con versiones rotas. Tus tests deben notar cada una.

## 📎 Resultado esperado:

Si ejecutas tus tests en la terminal, pasan:

```bash
pytest exercises/002-on-the-edge/test_shipping.py
```

```text
4 passed
```

El número depende de cuántos tests escribas.

## 💡 Pistas:

+ Cuando veas `>=`, `>`, `<=` o `<` en una regla, prueba el límite y el valor de al lado.

+ ¿Qué test fallaría si alguien escribiera `>` en lugar de `>=`?
