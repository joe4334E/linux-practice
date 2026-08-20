# 🐧 Caso 08 — Buscar Archivos

## 🎭 Situación
Heredaste un proyecto completo de un compañero que se graduó. El proyecto tiene decenas de subcarpetas con cientos de archivos: código fuente, configuraciones, scripts, documentos, logs, respaldos, y más. No tienes idea de cómo está organizado y necesitas encontrar archivos específicos para entender la estructura del proyecto antes de poder trabajar en él.

## 🎯 Misión
Encontrar archivos en una estructura de directorios compleja utilizando diferentes criterios de búsqueda: por nombre, por extensión, por tipo, por ubicación, y por fecha de modificación.

## 📋 Objetivos
- Encontrar todos los archivos con extensión `.py` en todo el proyecto
- Encontrar todos los archivos dentro de un subdirectorio específico
- Encontrar todos los archivos de registro (`.log`)
- Encontrar todos los scripts de shell (`.sh`)
- Encontrar un archivo específico por su nombre exacto
- Encontrar todos los archivos de imagen (`.png`, `.jpg`, `.svg`)
- Encontrar todos los archivos modificados recientemente

## 🚫 Restricciones
- Solo puedes usar la terminal, sin interfaz gráfica
- No está permitido usar editores como `nano`, `vim` ni `gedit`
- No puedes crear scripts ni usar programas que no se hayan enseñado en clase
- No se permite usar elExplorador de archivos del sistema operativo

## 📁 Situación inicial
```
laboratorio/
├── src/           (código fuente: .py, .html, .css, .js, imágenes)
│   ├── models/    (modelos de datos)
│   ├── views/     (vistas de la aplicación)
│   ├── templates/ (plantillas HTML)
│   └── static/    (archivos estáticos)
├── docs/          (documentación: .md, .pdf, imágenes)
│   └── arquitectura/ (diagramas)
├── tests/         (pruebas: .py, .json, reportes .txt)
│   ├── fixtures/  (datos de prueba)
│   └── results/   (reportes de resultados)
├── config/        (configuraciones: .ini, .conf, .env)
│   └── deployment/ (entornos de despliegue)
├── scripts/       (scripts de shell: .sh)
│   └── utils/     (utilidades)
├── data/          (datos del proyecto)
│   ├── seed/      (datos iniciales .csv)
│   ├── backups/   (respaldos .sql)
│   └── exports/   (reportes exportados)
├── logs/          (registros: .log)
│   └── archived/  (logs antiguos)
└── vendor/        (dependencias externas)
    └── lib/       (bibliotecas)
```

## ✅ Resultado esperado
1. Encuentras todos los archivos `.py` del proyecto
2. Encuentras todos los archivos dentro de `src/models/`
3. Encuentras todos los archivos `.log` en todo el proyecto
4. Encuentras todos los scripts `.sh`
5. Encuentras el archivo `database.py` en cualquier ubicación
6. Encuentras todas las imágenes (`.png`, `.jpg`, `.svg`)
7. Encuentras archivos modificados en los últimos días
8. Puedes combinar criterios para búsquedas más precisas

## 💡 Pistas
1. Existe un comando diseñado para buscar archivos en todo un árbol de directorios. Piensa en "encontrar" o "buscar" archivos, no contenido.
2. Puedes especificar el nombre del archivo, la extensión, o incluso el tipo (archivo regular, directorio, enlace simbólico).
3. Para buscar por fecha de modificación, el comando acepta parámetros como `-mtime` que significa "modificado hace X días".

## 🧪 Verificación
- Ejecuta `find laboratorio -name "*.py"` y verifica que aparecen todos los archivos Python
- Ejecuta `find laboratorio/src/models -type f` y verifica que están los 4 archivos del directorio models
- Ejecuta `find laboratorio -name "*.log"` y verifica que aparecen los archivos de registro
- Ejecuta `find laboratorio -name "*.sh"` y verifica que están los scripts
- Ejecuta `find laboratorio -name "database.py"` para encontrar el archivo específico
- Ejecuta `find laboratorio -name "*.png" -o -name "*.jpg" -o -name "*.svg"` para imágenes
- Cuenta el total de archivos con `find laboratorio -type f | wc -l`

## 🏆 Criterio de finalización
El laboratorio está completo cuando el estudiante puede demostrar al menos 6 de las 8 búsquedas solicitadas y explica cómo combinar criterios para hacer búsquedas más específicas.

