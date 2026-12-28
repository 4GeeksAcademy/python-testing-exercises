# `004` Tiene que fallar

Una app divide la cuenta de una cena. Hay valores que no tienen sentido, y la función debe rechazarlos:

| `split_bill(total, people)` | Resultado |
| --------------------------- | --------- |
| `split_bill(50, 4)` | `12.5` |
| Menos de 1 persona | `ValueError` con el mensaje `there must be at least one person` |
| Un total menor que 0 | `ValueError` con el mensaje `the total cannot be negative` |

Una función que lo acepta todo es tan peligrosa como una que calcula mal.

## 📝 Instrucciones:

1. En `test_bill.py`, escribe un test para el caso normal.

2. Escribe tests que comprueben que se rechazan estos valores: 0 personas, -1 personas y un total negativo. Comprueba también el mensaje.

3. No cambies `app.py`: es correcto. Haz clic en **Test**. Ejecuta tus tests varias veces: una con el `app.py` correcto y las demás con versiones rotas. Tus tests deben notar cada una.

## 📎 Resultado esperado:

Si ejecutas tus tests en la terminal, pasan:

```bash
pytest exercises/004-it-has-to-fail/test_bill.py
```

```text
4 passed
```

El número depende de cuántos tests escribas.

## 💡 Pistas:

+ Este test solo pasa si aparece el error y si su mensaje contiene ese texto:

  ```python
  def test_empty_text_is_rejected():
      with pytest.raises(ValueError, match="text is empty"):
          count_words("")
  ```

+ Pon una sola llamada dentro de cada `with`. Si hay dos, la segunda no se ejecuta nunca.
