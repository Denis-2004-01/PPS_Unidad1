# Tarea 3: Rango y lista

**Autor:** Denis (Denis-2004-01)

Usa `estaEnRango(valor, minimo, maximo)` y `estaEnLista(valor, lista)`.

## Estructura

```
tarea3_lista/
├── src/
│   ├── __init__.py
│   ├── autor.py
│   ├── lista.py            (programa principal)
│   └── validacion/
│       ├── __init__.py
│       └── funciones.py
├── tests/
│   ├── __init__.py
│   └── test_validacion.py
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
python src/lista.py
python -m unittest -v
```
