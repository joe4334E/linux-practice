# Caso 21 — Cron y Automatización Final (Ejercicios 18–20)

Que tu máquina trabaje sola.

## Ejercicio 18 — Primer crontab

- [ ] Programa `backup.sh` diario con `crontab -e`
- [ ] Entiende la sintaxis `* * * * *` y verifica con `crontab -l`

## Ejercicio 19 — Cron con log

- [ ] Redirige la salida del cron a un log: `>> ~/backups/cron.log 2>&1`
- [ ] Provoca una ejecución (o usa `* * * * *` temporal) y verifica que el log registra el run
- [ ] Depura un fallo típico: rutas relativas vs absolutas en cron

## Ejercicio 20 — Mini-proyecto: dev-setup.sh

Script integrador, todo lo del módulo:

- [ ] Valida el toolchain (reusa lógica de check-env.sh)
- [ ] Si recibe `-p nombre`: crea proyecto completo (como nuevo-proyecto.sh)
- [ ] Si recibe `-b dir`: registra backup diario de ese dir en crontab (sin duplicar la línea si ya existe)
- [ ] Idempotente: correrlo dos veces no rompe nada
- [ ] Mensaje final resumiendo qué hizo

## Verificación

```bash
crontab -l                          # línea de backup activa
cat ~/backups/cron.log              # ejecuciones registradas
./dev-setup.sh -p tienda && ./dev-setup.sh -b ~/tienda
```
