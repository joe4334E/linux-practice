#!/usr/bin/env python3
"""Modulo principal del sistema de gestion de inventario."""
import sys
from config import configuracion
from utils import validar_entrada, formatear_moneda

def iniciar_servidor():
    config = configuracion()
    print(f"Servidor iniciado en puerto {config['puerto']}")
    print(f"Base de datos: {config['base_datos']}")
    print("Sistema listo para recibir conexiones")
    return True

if __name__ == "__main__":
    iniciar_servidor()