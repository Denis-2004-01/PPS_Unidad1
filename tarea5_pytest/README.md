# Tarea 5: Tests con pytest

**Autor:** Denis (Denis-2004-01)

Los mismos casos de la tarea 4, con el framework de terceros pytest.
`conversion/` y `validacion/` son copias del código de las tareas 2 y 3.

## Estructura

```
tarea5_pytest/
├── src/
│   ├── __init__.py
│   ├── autor.py
│   ├── conversion/
│   │   ├── __init__.py
│   │   └── funciones.py
│   └── validacion/
│       ├── __init__.py
│       └── funciones.py
├── tests/
│   ├── __init__.py
│   ├── conftest.py
│   ├── test_binario.py
│   └── test_lista.py
├── .gitignore
├── requirements.txt
└── README.md
```

## Entorno virtual

```bash
python -m venv .venv
# Windows (PowerShell):  .venv\Scripts\Activate.ps1
# Linux / macOS:         source .venv/bin/activate
pip install -r requirements.txt
```

La única dependencia es pytest.

## Ejecución

Desde la carpeta de este proyecto:

```bash
python -m pytest -v
```
