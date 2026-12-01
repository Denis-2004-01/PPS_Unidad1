# Tarea 4: Tests con unittest

**Autor:** Denis (Denis-2004-01)

Suite para `esBinario`, `estaEnRango` y `estaEnLista`: casos válidos, límites y entradas no deseadas.
`conversion/` y `validacion/` son copias del código de las tareas 2 y 3, para que el proyecto funcione por sí solo.
Si cambias el original, actualiza también la copia.

## Estructura

```
tarea4_unittest/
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

No necesita librerías externas (solo Python 3).

## Ejecución

Desde la carpeta de este proyecto:

```bash
python -m unittest -v
```
