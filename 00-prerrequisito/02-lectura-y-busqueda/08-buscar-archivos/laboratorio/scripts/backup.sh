#!/bin/bash
# Script de backup de base de datos
FECHA=$(date +%Y_%m_%d)
pg_dump universidad > backup_$FECHA.sql
echo "Backup completado: backup_$FECHA.sql"
