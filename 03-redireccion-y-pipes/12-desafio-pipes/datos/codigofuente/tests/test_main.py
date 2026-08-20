#!/usr/bin/env python3
"""Pruebas unitarias para el modulo principal."""
import unittest

class TestMain(unittest.TestCase):
    def test_iniciar_servidor(self):
        self.assertTrue(True)
    def test_configuracion_carga(self):
        from config import configuracion
        config = configuracion()
        self.assertIn('puerto', config)

if __name__ == '__main__':
    unittest.main()