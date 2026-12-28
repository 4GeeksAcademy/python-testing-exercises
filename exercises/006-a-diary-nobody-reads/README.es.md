# `006` Un diario que nadie lee

Tu app guarda un diario en un archivo:

| Función | Qué hace |
| ------- | -------- |
| `add_entry(path, text)` | Añade una línea al final del archivo. Si el archivo no existe, lo crea |
| `read_entries(path)` | Retorna una lista con las líneas, o `[]` si el archivo no existe |

Si tus tests escriben en el diario de verdad, un día lo destruirán. Necesitan su propia carpeta.

## 📝 Instrucciones:

1. En `test_diary.py`, escribe al menos tres tests con `tmp_path`: leer un diario que no existe, guardar una entrada y guardar dos entradas en orden.

2. En uno de ellos, comprueba directamente el contenido del archivo, sin `read_entries`.

3. No cambies `app.py`: es correcto. Haz clic en **Test**. Ejecuta tus tests varias veces: una con el `app.py` correcto y las demás con versiones rotas. Tus tests deben notar cada una.

## 📎 Resultado esperado:

Si ejecutas tus tests en la terminal, pasan:

```bash
pytest exercises/006-a-diary-nobody-reads/test_diary.py
```

```text
4 passed
```

El número depende de cuántos tests escribas.

## 💡 Pistas:

+ `tmp_path` es una fixture que `pytest` ya trae. Le da a cada test una carpeta vacía:

  ```python
  def test_save_name(tmp_path):
      path = tmp_path / "name.txt"
      save_name(path, "Ana")
      assert path.read_text(encoding="utf-8") == "Ana"
  ```

+ Si solo compruebas con `read_entries`, dos bugs pueden taparse entre sí: uno al escribir y otro al leer.
