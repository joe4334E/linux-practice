#!/bin/bash
# Script de migración de base de datos
echo "Ejecutando migraciones..."
python manage.py migrate
echo "Migraciones completadas"
