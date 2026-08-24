#!/usr/bin/env python3
"""Modulo de configuracion del sistema."""
import os

configuracion_base = {
    'puerto': int(os.environ.get('PORT', 8080)),
    'base_datos': os.environ.get('DB_URL', 'sqlite:///inventario.db'),
    'debug': os.environ.get('DEBUG', 'False').lower() == 'true',
    'secret_key': os.environ.get('SECRET_KEY', 'cambiar-en-produccion'),
    'max_conexiones': 50,
    'timeout': 30,
}

def configuracion():
    return configuracion_base.copy()