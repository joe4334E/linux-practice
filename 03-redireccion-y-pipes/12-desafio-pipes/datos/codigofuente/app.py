#!/usr/bin/env python3
"""Aplicacion web principal."""
from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route('/')
def index():
    return jsonify({"mensaje": "API de Inventario v2.1"})

@app.route('/api/productos', methods=['GET'])
def obtener_productos():
    return jsonify({"productos": [], "total": 0})

@app.route('/api/productos', methods=['POST'])
def crear_producto():
    data = request.get_json()
    return jsonify({"exito": True, "id": 1})

if __name__ == '__main__':
    app.run(debug=True, port=8080)