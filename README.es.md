<!-- hide -->

# 🐍 Testing en Python en 4Geeks Academy

> Por [@ehiber](https://github.com/ehiber) y [otros colaboradores](https://github.com/4GeeksAcademy/python-testing-exercises/graphs/contributors) de [4Geeks Academy](https://4geeks.com/)

_These instructions are also available in [English](https://github.com/4GeeksAcademy/python-testing-exercises/blob/main/README.md) :us:_

<!-- endhide -->

### 10 ejercicios autocorregidos de Python

Ahora los tests los escribes tú. Cada ejercicio los enfrenta a versiones rotas del código: un buen test es el que falla cuando tiene que fallar.

## ¿Qué vas a practicar?

| Ejercicios | Qué practicas |
| ---------- | ------------- |
| `001-002` | Escribir un test y elegir los valores donde se esconden los bugs |
| `003-004` | `parametrize` y errores que deben ocurrir |
| `005-006` | Fixtures y archivos que no dejan rastro |
| `007-008` | Sustituir un servicio y probar código asíncrono |
| `009` | Escribir el código a partir de los tests |
| `010` | Una suite completa, contra diez bugs |

- **Dificultad:** intermedia
- **Duración:** unas 4 horas
- **Antes de empezar:** necesitas funciones, listas, diccionarios, archivos, `raise`, y `async` y `await`.

<!-- hide -->

## Instalación en un clic (recomendado)

Abre en [Codespaces](https://codespaces.new/?repo=4GeeksAcademy/python-testing-exercises).

> Cuando VS Code esté abierto, LearnPack debería iniciar automáticamente. Si no ocurre, ejecuta `learnpack start` en la terminal.

## Instalación local

1. Asegúrate de tener instalados [Node.js](https://nodejs.org) 18+ y [Python](https://www.python.org) 3.15+.

2. Instala LearnPack, el plugin de Python y las herramientas de testing:

```bash
npm i @learnpack/learnpack -g && learnpack plugins:install @learnpack/python
pip3 install pytest==9.2.0 pytest-testdox==3.1.0 pytest-asyncio==1.5.0 mock
```

3. Clona este repositorio e inicia los ejercicios:

```bash
git clone https://github.com/4GeeksAcademy/python-testing-exercises.git
cd python-testing-exercises
learnpack start
```

<!-- endhide -->

## ¿Cómo están organizados los ejercicios?

Cada carpeta de ejercicio contiene:

1. `README.md` / `README.es.md`: las instrucciones (inglés / español).
2. `app.py`: el código que vas a probar. Es correcto, salvo en el ejercicio `009`, donde lo escribes tú.
3. `test_<tema>.py`: **tus tests**. Los escribes aquí.
4. `test.py`: el corrector automático. Ejecuta tus tests con el código correcto y con versiones rotas.

Haz clic en **Run** para ejecutar tu `app.py` y en **Test** para evaluarlo.

## Sigue practicando

- [Depuración en Python](https://github.com/4GeeksAcademy/python-debugging-exercises/blob/main/README.es.md): encuentra y corrige los bugs que descubren tus tests.
- [Programación asíncrona en Python](https://github.com/4GeeksAcademy/python-async-exercises/blob/main/README.es.md): para repasar `async`, `await` y `gather`.

## Colaboradores

Gracias a [todos los colaboradores](https://github.com/4GeeksAcademy/python-testing-exercises/graphs/contributors). ¿Encontraste un error? [Abre un issue](https://github.com/4GeeksAcademy/python-testing-exercises/issues/new).
