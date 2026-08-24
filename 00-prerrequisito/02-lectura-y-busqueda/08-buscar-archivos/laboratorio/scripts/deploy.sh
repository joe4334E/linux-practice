#!/bin/bash
# Script de despliegue a producción
echo "Desplegando a producción..."
docker-compose up -d
echo "Despliegue completado"
