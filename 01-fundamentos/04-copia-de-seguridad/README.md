# 🐧 Caso 04 — La Copia de Seguridad

## 🎭 Situación

Estás trabajando en un proyecto de programación que tiene varias semanas de desarrollo: módulos de código, documentación, tests y archivos de datos. El viernes tienes que hacer cambios importantes en la configuración del servidor y refactorizar parte del código, pero tu profesor te advirtió que **nunca se debe modificar un proyecto sin antes crear una copia de seguridad**.

Después de hacer las modificaciones, te das cuenta de que por error borraste un archivo de datos importante que contiene información de usuarios. Afortunadamente, si creaste la copia de seguridad correctamente, el archivo debería estar intacto ahí.

## 🎯 Misión

Crear una copia de seguridad completa del proyecto antes de hacer cambios, modificar algunos archivos, recuperar un archivo eliminado desde la copia de seguridad, y verificar que ambos directorios tengan el contenido correcto.

## 📋 Objetivos

- [ ] Crear una copia recursiva completa del directorio `proyecto/` usando `cp -r`
- [ ] Modificar al menos un archivo dentro del directorio original
- [ ] Eliminar accidentalmente un archivo de datos
- [ ] Recuperar el archivo eliminado desde la copia de seguridad
- [ ] Verificar que tanto `proyecto/` como `proyecto_backup/` existan y tengan el contenido correcto

## 🚫 Restricciones

- Solo puedes usar la terminal de comandos
- No está permitido usar interfaces gráficas (nautilus, dolphin, etc.)
- No puedes crear scripts automatizados (bash scripts, python, etc.)
- Solo puedes usar los comandos vistos en clase: `cp`, `cp -r`, `mv`, `rm`
- No puedes instalar programas adicionales

## 📁 Situación inicial

El directorio `proyecto/` contiene un proyecto web con código, documentación, tests y datos:

```
proyecto/
├── src/
│   ├── main.py
│   ├── utils.py
│   ├── config.py
│   └── database.py
├── docs/
│   ├── README.md
│   ├── cambiarlo.txt
│   └── enlaces_utiles.txt
├── tests/
│   ├── test_main.py
│   └── test_utils.py
├── datos/
│   ├── usuarios.csv
│   └── configuracion.json
└── Makefile
```

No existe ningún directorio `proyecto_backup/`.

## ✅ Resultado esperado

```
proyecto/
├── src/
│   ├── main.py (modificado)
│   ├── utils.py (puede estar modificado)
│   ├── config.py (modificado)
│   └── database.py
├── docs/
│   ├── README.md
│   ├── cambiarlo.txt
│   └── enlaces_utiles.txt
├── tests/
│   ├── test_main.py
│   └── test_utils.py
├── datos/
│   ├── configuracion.json
│   └── usuarios.csv (restaurado desde el backup)
└── Makefile

proyecto_backup/
├── src/
│   ├── main.py (copia original)
│   ├── utils.py (copia original)
│   ├── config.py (copia original)
│   └── database.py
├── docs/
│   ├── README.md
│   ├── cambiarlo.txt
│   └── enlaces_utiles.txt
├── tests/
│   ├── test_main.py
│   └── test_utils.py
├── datos/
│   ├── usuarios.csv (copia original)
│   └── configuracion.json
└── Makefile
```

## 💡 Pistas

1. **Crea la copia primero**: Antes de tocar nada, necesitas duplicar toda la carpeta `proyecto/`. Piensa en cómo copiar un directorio completo con todo su contenido. El comando `cp` solo copia archivos individuales por defecto.

2. **Modifica algo y borra algo**: Después de la copia, cambia el valor de `PORT` en `config.py` de 8080 a 3000, y luego borra el archivo `datos/usuarios.csv` con `rm`.

3. **Recupera desde el backup**: El archivo que borraste debería existir intacto en `proyecto_backup/datos/`. Copia ese archivo de vuelta a `proyecto/datos/` usando `cp` con la ruta completa.

## 🧪 Verificación

```bash
# Verificar que ambos directorios existen
ls -d proyecto/ proyecto_backup/

# Verificar que proyecto_backup tiene el contenido original
cat proyecto_backup/datos/usuarios.csv
# Debe mostrar: id,nombre,email / 1,Ana,ana@mail.com / 2,Bob,bob@mail.com

# Verificar que usuarios.csv fue restaurado en proyecto/
cat proyecto/datos/usuarios.csv
# Debe mostrar lo mismo que el backup

# Verificar que config.py fue modificado
cat proyecto/src/config.py
# Debe mostrar PORT = 3000 (o el valor que le hayas puesto)

# Verificar que config.py ORIGINAL sigue igual en el backup
cat proyecto_backup/src/config.py
# Debe mostrar PORT = 8080

# Contar archivos en ambos directorios
find proyecto/ -type f | wc -l
find proyecto_backup/ -type f | wc -l
# Ambos deben mostrar 12 archivos
```

## 🏆 Criterio de finalización

El laboratorio está completo cuando:

- [ ] Existe el directorio `proyecto_backup/` con una copia exacta del proyecto original
- [ ] Se modificó al menos un archivo en `proyecto/src/`
- [ ] El archivo `datos/usuarios.csv` fue restaurado desde el backup
- [ ] `proyecto_backup/datos/usuarios.csv` contiene los datos originales intactos
- [ ] `proyecto/src/config.py` tiene un valor diferente al del backup
- [ ] Ambos directorios contienen los mismos 12 archivos

