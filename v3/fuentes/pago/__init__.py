"""Fuentes de pago: apagadas salvo que pongas tu clave en .env."""
from . import ieee, sciencedirect, springer, wos
from .base import clave

PROVEEDORES = {"sciencedirect": sciencedirect, "springer": springer, "ieee": ieee, "wos": wos}


def activas():
    """Nombres de los conectores con clave en .env."""
    return [n for n, m in PROVEEDORES.items() if clave(m.NOMBRE)]


def buscar(consulta, n=25):
    """Junta resultados de las fuentes activas; un error no tumba a las demás."""
    registros, avisos = [], []
    for nombre in activas():
        try:
            registros += PROVEEDORES[nombre].buscar(consulta, n)
        except Exception as e:
            avisos.append(f"{nombre}: {e}")
    return registros, avisos
