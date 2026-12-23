# `013` Visitantes únicos

Un museo apunta a cada persona que entra. Algunas entran más de una vez.

Un set es muy rápido para responder una pregunta: **¿está este elemento dentro?** Se escribe con `in`:

```py
seen = {"Ana", "Luis"}
"Ana" in seen  # True
seen.add("Eva")
```

`set()` crea un set vacío. `{}` no: crea un diccionario vacío.

## 📝 Instrucciones:

1. `count_unique(visitors)` retorna cuántas personas **distintas** entraron.

2. `first_visits(visitors)` retorna una **lista** sin nombres repetidos, en el orden en que cada persona entró por primera vez.

## 📎 Ejemplo:

```py
visitors = ["Luis", "Ana", "Luis", "Eva", "Ana"]
count_unique(visitors)  # 3
first_visits(visitors)  # ['Luis', 'Ana', 'Eva']
```

## 💡 Pistas:

+ Un set no tiene orden, así que `list(set(visitors))` puede darte los nombres en cualquier orden.

+ Usa un set para las personas que ya has visto y una lista para el resultado.
