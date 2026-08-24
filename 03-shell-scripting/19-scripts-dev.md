# Caso 19 — Scripts de Desarrollador (Ejercicios 7–12)

Scripts que un dev usa de verdad a diario.

## Ejercicio 7 — Exit codes

- [ ] Script que valide algo (ej. que exista un archivo) y devuelva 0 (éxito) o 1 (fallo)
- [ ] Encadenar: `./valida.sh && echo "todo bien"`

## Ejercicio 8 — Funciones

- [ ] Refactorizar el ejercicio 7 usando al menos 2 funciones (`validar`, `reportar`)

## Ejercicio 9 — nuevo-proyecto.sh

- [ ] Recibe un nombre (`$1`), valida que no venga vacío
- [ ] Crea estructura: `src/`, `tests/`, `README.md`, `.gitignore`
- [ ] `git init` + primer commit

## Ejercicio 10 — backup.sh

- [ ] Comprime un directorio con `tar` incluyendo fecha en el nombre del `.tar.gz`
- [ ] Borra backups con más de 7 días usando `find -mtime`

## Ejercicio 11 — errores.sh

- [ ] Dado un log: cuenta ERROR y WARNING con `grep -c` e imprime resumen

## Ejercicio 12 — check-env.sh

- [ ] Con `command -v`: verifica git, node, python3, gcc, php
- [ ] Imprime los instalados y los faltantes; exit code 1 si falta alguno

## Verificación

```bash
nuevo-proyecto.sh mi-app      # estructura + repo git creados
backup.sh ~/mi-app            # .tar.gz con fecha en backups/
./check-env.sh; echo $?       # 0 si toolchain completo
```
