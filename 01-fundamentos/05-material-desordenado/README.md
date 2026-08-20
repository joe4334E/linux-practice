# 🐧 Caso 05 — Material de Clase Desordenado

## 🎭 Situación

Un profesor de Sistemas Operativos tiene todo el material del semestre acumulado en una sola carpeta sin ningún orden: apuntes de clases, diapositivas, fotos de la pizarra, ejercicios resueltos, exámenes anteriores, calificaciones y archivos temporales de todo tipo. Hay carpetas viejas con copias duplicadas y una carpeta temporal llena de basura.

Te contrataron como asistente de cátedra para organizar todo esto en una estructura profesional y limpia antes de que comience el próximo semestre. Debes clasificar cada archivo por tipo, eliminar los duplicados y los archivos obsoletos, y crear una estructura de carpetas clara y lógica.

## 🎯 Misión

Reorganizar el directorio `material/` creando subcarpetas por categoría, moviendo cada archivo a su lugar correcto, eliminando duplicados y archivos temporales, y dejando una estructura profesional y navegable.

## 📋 Objetivos

- [ ] Crear subcarpetas organizadas por tipo de contenido dentro de `material/`
- [ ] Mover cada archivo a su carpeta correspondiente según su tipo
- [ ] Eliminar la carpeta `ancias/` (contiene solo duplicados obsoletos)
- [ ] Eliminar la carpeta `temporal/` (contiene solo basura)
- [ ] Eliminar archivos obsoletos como `parcial_2023.txt` y `borrador_programa.txt`
- [ ] Verificar que la estructura final esté limpia y completa

## 🚫 Restricciones

- Solo puedes usar la terminal de comandos
- No está permitido usar interfaces gráficas (nautilus, dolphin, etc.)
- No puedes crear scripts automatizados (bash scripts, python, etc.)
- Solo puedes usar los comandos vistos en clase: `mkdir`, `mv`, `cp`, `rm`
- No puedes instalar programas adicionales

## 📁 Situación inicial

El directorio `material/` contiene un desorden total con 25+ archivos y carpetas:

```
material/
├── clase_01_introduccion.txt
├── clase_02_procesos.txt
├── clase_03_memoria.txt
├── clase_04_interrupciones.txt
├── clase_05_almacenamiento.txt
├── diapositiva_clase1.ppt
├── diapositiva_clase2.ppt
├── diapositiva_clase3.ppt
├── foto_pizarra_clase2.jpg
├── foto_pizarra_clase5.jpg
├── ejercicio_resuelto_01.txt
├── ejercicio_resuelto_02.txt
├── parcial_2024.txt
├── parcial_2023.txt
├── calificaciones_parcial1.csv
├── calificaciones_parcial2.csv
├── nota_curso.txt
├── enlace_video_clase4.txt
├── repaso_general.txt
├── borrador_programa.txt
├── programa_final.txt
├── examen_modelo.txt
├── fotos_campo/
│   └── excursion_laboratorio.jpg
├── ancias/
│   ├── clase_01_copia.txt
│   ├── diapo_vieja.ppt
│   └── notas_borrador.txt
└── temporal/
    ├── archivo_prueba.txt
    ├── 临时_file.txt
    └── screenshot_error.png
```

## ✅ Resultado esperado

```
material/
├── clases/
│   ├── clase_01_introduccion.txt
│   ├── clase_02_procesos.txt
│   ├── clase_03_memoria.txt
│   ├── clase_04_interrupciones.txt
│   └── clase_05_almacenamiento.txt
├── presentaciones/
│   ├── diapositiva_clase1.ppt
│   ├── diapositiva_clase2.ppt
│   └── diapositiva_clase3.ppt
├── ejercicios/
│   ├── ejercicio_resuelto_01.txt
│   └── ejercicio_resuelto_02.txt
├── examenes/
│   ├── parcial_2024.txt
│   └── examen_modelo.txt
├── calificaciones/
│   ├── calificaciones_parcial1.csv
│   └── calificaciones_parcial2.csv
├── recursos/
│   ├── foto_pizarra_clase2.jpg
│   ├── foto_pizarra_clase5.jpg
│   ├── enlace_video_clase4.txt
│   └── excursion_laboratorio.jpg
├── documentos/
│   ├── nota_curso.txt
│   ├── repaso_general.txt
│   └── programa_final.txt
└── (archivos antiguos y temporales eliminados)
```

## 💡 Pistas

1. **Analiza primero lo que tienes**: Antes de mover nada, mira todos los archivos con `ls` y piensa en categorías. Lee algunos archivos con `cat` para saber de qué tratan. No todos los `.txt` son iguales.

2. **Crea las carpetas antes de mover**: Define 7 categorías (clases, presentaciones, ejercicios, exámenes, calificaciones, recursos, documentos) y crea todas las carpetas con `mkdir` antes de empezar a mover archivos.

3. **Elimina lo que sobra**: Las carpetas `ancias/` y `temporal/` contienen basura. Puedes eliminarlas con `rm -r`. También hay archivos obsoletos como el parcial de 2023 y el borrador del programa.

## 🧪 Verificación

```bash
# Verificar que existen las 7 carpetas organizadas
ls material/
# Debe mostrar: calificaciones/ clases/ documentos/ ejercicios/ examenes/ presentaciones/ recursos/

# Verificar contenido de cada carpeta
ls material/clases/
ls material/presentaciones/
ls material/ejercicios/
ls material/examenes/
ls material/calificaciones/
ls material/recursos/
ls material/documentos/

# Verificar que NO existen carpetas de basura
ls material/ancias/ 2>&1  # Debe fallar
ls material/temporal/ 2>&1  # Debe fallar
ls material/fotos_campo/ 2>&1  # Debe fallar

# Verificar que no quedan archivos sueltos en la raíz
ls material/*.txt material/*.ppt material/*.csv material/*.jpg 2>&1
# Debe fallar o no mostrar nada

# Contar archivos totales
find material/ -type f | wc -l
# Debe mostrar 18 archivos
```

## 🏆 Criterio de finalización

El laboratorio está completo cuando:

- [ ] Existen las 7 subcarpetas: `clases/`, `presentaciones/`, `ejercicios/`, `examenes/`, `calificaciones/`, `recursos/`, `documentos/`
- [ ] Cada archivo está en la subcarpeta que le corresponde
- [ ] Las carpetas `ancias/`, `temporal/` y `fotos_campo/` fueron eliminadas
- [ ] No quedan archivos sueltos en la raíz de `material/`
- [ ] El archivo `parcial_2023.txt` fue eliminado (obsoleto)
- [ ] El archivo `borrador_programa.txt` fue eliminado (obsoleto)
- [ ] No hay duplicados (como `clase_01_copia.txt`)

