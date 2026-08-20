#!/usr/bin/env python3
"""Version 2.0 - Sistema con base de datos."""
import sqlite3
def conectar():
    conn = sqlite3.connect('inventario.db')
    return conn
print("Sistema de Inventario v2.0")