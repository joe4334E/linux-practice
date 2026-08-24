# Caso 18 — Fundamentos de Bash (Ejercicios 1–6)

Todo script empieza con shebang `#!/bin/bash`, se hace ejecutable con `chmod +x` y se edita con `nano`.

## Ejercicio 1 — hola.sh

- [ ] Script que imprima tu nombre con `echo`
- [ ] Ejecutarlo con `./hola.sh` y con `bash hola.sh`; anota la diferencia

## Ejercicio 2 — saludo.sh

- [ ] Recibe un nombre por parámetro (`$1`) e imprime "Hola, $1"
- [ ] Si falta el parámetro, muestra cómo se usa y sale con exit code 1

## Ejercicio 3 — datos.sh (interactivo)

- [ ] Con `read` pregunta nombre y edad, luego los imprime

## Ejercicio 4 — existe.sh

- [ ] Recibe una ruta; con `if` + test `-f` / `-d` reporta si es archivo, directorio o no existe

## Ejercicio 5 — renombrar.sh

- [ ] Con `for`: renombra en lote todos los `.txt` de una carpeta a `.md`

## Ejercicio 6 — csv.sh

- [ ] Con `while read`: recorre un CSV línea por línea e imprime cada campo separado

## Verificación

```bash
ls -l *.sh                 # todos ejecutables
./existe.sh /tmp           # respuesta correcta
./saludo.sh Ana            # Hola, Ana
```
