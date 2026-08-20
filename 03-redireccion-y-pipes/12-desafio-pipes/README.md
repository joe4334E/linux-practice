# 🐧 Caso 12 — Desafio Final: Operaciones Combinadas

## 🎭 Situación

El CEO de una startup recien incorporada, un ex companero de clase, te llama desesperado. La empresa esta completamente desorganizada: hay carpetas con nombres incorrectos, archivos mezclados en lugares equivocados, archivos temporales que nadie limpio, y ceros de logs de errores sin revisar. Necesita que entres al sistema, audits toda la estructura, organices todo, encuentres informacion critica, generes reportes y le entregues un workspace profesional y limpio. Esta es la prueba definitiva de todo lo que has aprendido.

## 🎯 Misión

Auditar, organizar y limpiar toda la estructura de archivos de la empresa. Encontrar informacion critica en los logs, generar reportes combinados con pipes y redireccion, y entregar un workspace completamente organizado y profesional.

## 📋 Objetivos

- Explorar y comprender la estructura de archivos completa existente
- Corregir los nombres de las carpetas que tienen errores de ortografia
- Crear una estructura de directorios limpia y organizada
- Mover cada archivo a su ubicacion correcta
- Eliminar directorios vacios y archivos temporales
- Encontrar todos los archivos Python del proyecto
- Leer archivos clave para comprender el proyecto
- Filtrar errores y advertencias de los logs del sistema
- Generar un reporte resumen usando pipes y redireccion
- Verificar que la estructura final esta correcta

## 🚫 Restricciones

- Solo puedes usar la terminal, sin interfaces graficas
- No esta permitido crear scripts (`.sh`, `.py`, etc.)
- Solo puedes usar comandos vistos en clase: `pwd`, `ls`, `cd`, `mkdir`, `cp`, `mv`, `rm`, `cat`, `less`, `head`, `tail`, `grep`, `find`, `wc`, `sort`, `uniq`, y operadores `>`, `>>`, `|`
- No puedes instalar software adicional

## 📁 Situación inicial

```
12-desafio-pipes/
└── datos/
    ├── urgentest_              (typo en nombre)
    │   ├── informe_VENTAS_Q3.txt
    │   ├── informe_VENTAS_Q4.txt
    │   └── datos_clientes.csv
    ├── imagenes_para_web/
    │   ├── logo_empresa_v1.png
    │   ├── logo_empresa_v2.png
    │   ├── banner_navidad.jpg
    │   ├── banner_verano.jpg
    │   ├── foto_equipo_2024.jpg
    │   └── screenshot_dashboard.png
    ├── codigofuente/           (typo en nombre)
    │   ├── main.py
    │   ├── app.py
    │   ├── config.py
    │   ├── utils.py
    │   ├── old_version/
    │   │   ├── main_v1.py
    │   │   ├── main_v2.py
    │   │   └── app_old.py
    │   └── tests/
    │       ├── test_main.py
    │       └── test_app.py
    ├── docs_mejzcla/          (typo en nombre)
    │   ├── manual usuario.txt
    │   ├── guia rapida.txt
    │   ├── FAQ.txt
    │   ├── politica_privacidad.txt
    │   └── terminos_uso.txt
    ├── respaldos/
    │   ├── backup_completo_ene.tar.gz
    │   ├── backup_completo_feb.tar.gz
    │   ├── backup_completo_mar.tar.gz
    │   └── backup_parcial_abr.tar.gz
    ├── temp_data/              (debe eliminarse)
    │   ├── archivo_prueba1.txt
    │   ├── archivo_prueba2.txt
    │   ├── test_temp.csv
    │   └── debug_output.log
    ├── notas_reunion/
    │   ├── reunion_01_enero.txt
    │   ├── reunion_02_febrero.txt
    │   ├── reunion_03_marzo.txt
    │   ├── reunion_04_abril.txt
    │   ├── reunion_05_mayo.txt
    │   └── reunion_06_junio.txt
    ├── clientes/
    │   ├── cliente_alpha.txt
    │   ├── cliente_beta.txt
    │   ├── cliente_gamma.txt
    │   ├── cliente_delta.txt
    │   └── cliente_epsilon.txt
    ├── _configuracion/
    │   ├── config_produccion.ini
    │   ├── config_desarrollo.ini
    │   └── config_testing.ini
    ├── LOTES/
    │   ├── lote_001.xlsx
    │   ├── lote_002.xlsx
    │   ├── lote_003.xlsx
    │   └── lote_004.xlsx
    ├── mixto/
    │   ├── factura_001.txt
    │   ├── nota_credito_001.txt
    │   ├── presupuesto_q1.txt
    │   ├── presupuesto_q2.txt
    │   ├── acta_reunion.txt
    │   ├── presentacion_inversionistas.ppt
    │   └── video_tutorial.mp4
    ├── empty_dirs/
    │   ├── carpeta_vacia_1/
    │   ├── carpeta_vacia_2/
    │   └── nueva_carpeta/
    ├── registro_actividades.log
    ├── base_datos_clientes.csv
    ├── inventario_productos.csv
    ├── errores_sistema.log
    ├── README_proyecto.txt
    ├── LICENSE.txt
    ├── CHANGELOG.txt
    ├── TODO.txt
    └── .gitignore
```

## ✅ Resultado esperado

Al finalizar deberias haber:

1. **Explorado** toda la estructura usando `ls -R` o `find`
2. **Corregido** los nombres de carpetas con errores (`urgentest_` -> `documentos/`, `codigofuente/` -> `codigo/`, `docs_mejzcla/` -> `documentos/`)
3. **Creado** una estructura limpia con carpetas tematicas: `documentos/`, `imagenes/`, `codigo/`, `respaldos/`, `config/`
4. **Movido** todos los archivos a su ubicacion correcta
5. **Eliminado** la carpeta `temp_data/` y `empty_dirs/`
6. **Encontrado** todos los archivos `.py` del proyecto
7. **Leido** al menos 3 archivos clave para entender el proyecto
8. **Filtrado** los errores del archivo `errores_sistema.log`
9. **Generado** un archivo `reporte_final.txt` con resumen usando pipes
10. **Verificado** que la estructura final esta limpia y organizada

## 💡 Pistas

1. Para ver toda la estructura de una vez, usa `find datos -type f` o explora capa por capa con `ls`. Primero necesitas entender que hay antes de mover nada. Usa `ls -R` para ver todo recursivamente.

2. Para mover archivos entre carpetas, usa `mv origen destino`. Para crear la nueva estructura, usa `mkdir -p` para crear carpetas anidadas de golpe. Por ejemplo: `mkdir -p documentos/informes`.

3. Para generar el reporte final, combina comandos con pipes. Por ejemplo: `cat archivo | grep patron | wc -l > reporte.txt`. Puedes usar `>>` para ir agregando secciones al reporte sin sobreescribir lo anterior.

## 🧪 Verificación

```bash
# Verificar que no existen carpetas con errores de ortografia
ls datos/urgentest_ datos/codigofuente datos/docs_mejzcla 2>&1 | grep -v "No such file"

# Verificar que temp_data fue eliminada
ls datos/temp_data 2>&1

# Verificar estructura limpia
ls -la datos/

# Verificar que los archivos .py estan en su lugar
find datos -name "*.py" -type f

# Verificar que el reporte final existe
cat datos/reporte_final.txt 2>/dev/null || echo "No existe"

# Contar archivos totales en la estructura final
find datos -type f | wc -l
```

## 🏆 Criterio de finalización

El laboratorio esta completo cuando:

- [ ] Se corrigieron los nombres de todas las carpetas con errores
- [ ] Se creo una estructura limpia con al menos 5 carpetas organizadas
- [ ] Todos los archivos estan en su ubicacion correcta
- [ ] La carpeta `temp_data` fue eliminada completamente
- [ ] La carpeta `empty_dirs` fue eliminada completamente
- [ ] Se encontraron y reportaron todos los archivos Python
- [ ] Se genero un reporte resumen con informacion de los logs
- [ ] Se verifico la estructura final con comandos de busqueda
- [ ] Se usaron al menos 5 comandos diferentes en las operaciones

