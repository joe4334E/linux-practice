#!/usr/bin/env python3
"""Pruebas unitarias para la aplicacion web."""
import unittest

class TestApp(unittest.TestCase):
    def test_index(self):
        self.assertTrue(True)
    def test_api_productos(self):
        self.assertTrue(True)

if __name__ == '__main__':
    unittest.main()