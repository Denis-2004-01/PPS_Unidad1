from autor import firma


def pytest_report_header(config):
    """Muestra la autoría en la cabecera de pytest."""
    return firma("Tarea 5 - pytest").splitlines()
