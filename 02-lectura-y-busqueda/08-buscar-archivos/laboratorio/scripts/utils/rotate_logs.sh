#!/bin/bash
# Rotar archivos de log
find /var/log/app -name "*.log" -mtime +30 -exec gzip {} \;
echo "Logs rotados correctamente"
