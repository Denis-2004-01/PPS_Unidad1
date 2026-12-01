"""Firma de autoría que aparece en cada ejecución."""
import getpass
import platform
from datetime import datetime

AUTOR = "Denis (GitHub: Denis-2004-01)"  # Pon aquí tu nombre y apellidos


def firma(tarea):
    """Devuelve una cabecera con autor, usuario, equipo, fecha y hora."""
    ahora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    return (f"=== {tarea} | Autor: {AUTOR} ===\n"
            f"=== {getpass.getuser()}@{platform.node()} | {ahora} ===")
