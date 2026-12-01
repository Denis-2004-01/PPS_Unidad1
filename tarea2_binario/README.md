# Tarea 2: Binario a decimal

**Autor:** Denis (Denis-2004-01)

Pide un número binario, lo valida con `esBinario(strbinario)` y lo muestra en decimal.

## Estructura

```
tarea2_binario/
├── src/
│   ├── __init__.py
│   ├── autor.py
│   ├── binario.py          (programa principal)
│   └── conversion/
│       ├── __init__.py
│       └── funciones.py
├── tests/
│   ├── __init__.py
│   └── test_conversion.py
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
python src/binario.py
python -m unittest -v
```
