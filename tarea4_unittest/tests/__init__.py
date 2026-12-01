"""Añade src/ a la ruta de importación."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from autor import firma  # noqa: E402

print(firma("Tarea 4 - unittest"), file=sys.stderr)
