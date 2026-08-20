#!/usr/bin/env python3
"""Funciones utilitarias del sistema."""
import re

def validar_entrada(texto):
    if not texto or not texto.strip():
        return False
    patron = re.compile(r'[<>"\';(){}]')
    return not patron.search(texto)

def formatear_moneda(cantidad):
    return f"${cantidad:,.2f}"

def calcular_descuento(precio, porcentaje):
    if porcentaje < 0 or porcentaje > 100:
        raise ValueError("El porcentaje debe estar entre 0 y 100")
    return precio * (1 - porcentaje / 100)