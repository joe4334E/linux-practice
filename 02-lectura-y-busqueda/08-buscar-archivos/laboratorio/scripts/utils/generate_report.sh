#!/bin/bash
# Generar reporte mensual
python generate_report.py --month=$(date +%m) --year=$(date +%Y)
echo "Reporte generado"
