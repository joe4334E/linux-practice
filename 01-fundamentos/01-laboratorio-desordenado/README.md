# 🐧 Caso 01 — El Laboratorio Desordenado

## 🎭 Situación

La universidad tiene un directorio compartido en el laboratorio de cómputo donde los estudiantes de distintas materias depositan archivos. El último fin de semana, alguien ejecutó un script mal configurado y **todos los archivos quedaron mezclados en una sola carpeta**. No hay subcarpetas, no hay orden: archivos de matemáticas junto a recetas de cocina, facturas de luz con ejercicios de SQL, y un ensayo de poética al lado de un archivo de configuración de red.

El semestre está por terminar y los profesores necesitan que el directorio quede organizado por área temática antes de la revisión de este viernes. Tu compañera de pasantía te pidió que lo arregles, pero solo tienes acceso a la terminal — no hay interfaz gráfica disponible en ese equipo.

## 🎯 Misión

Reorganizar el directorio `laboratorio/` creando subcarpetas por área temática y moviendo cada archivo a su ubicación correcta, de modo que el directorio quede limpio y clasificado.

## 📋 Objetivos

- [ ] Crear las subcarpetas necesarias dentro de `laboratorio/`
- [ ] Mover cada archivo a su carpeta correspondiente según su contenido
- [ ] Mantener el archivo `nota_importante.txt` en la raíz del directorio
- [ ] Verificar que no queden archivos sueltos fuera de sus carpetas
- [ ] Practicar el uso de `pwd`, `ls`, `cd`, `mkdir` y `mv`

## 🚫 Restricciones

- Solo puedes usar la terminal de comandos
- No está permitido usar interfaces gráficas (nautilus, dolphin, etc.)
- No puedes crear scripts automatizados (bash scripts, python, etc.)
- Solo puedes usar los comandos vistos en clase: `pwd`, `ls`, `cd`, `mkdir`, `mv`
- No puedes instalar programas adicionales

## 📁 Situación inicial

El directorio `laboratorio/` contiene 20 archivos sueltos sin ninguna subcarpeta:

```
laboratorio/
├── algebra.parcial
├── termodinamica.tarea
├── programacion.py
├── sql.ejercicio
├── poetica.ensayo
├── anatomia.apuntes
├── economia.resumen
├── historia_central.txt
├── foto_laboratorio.png
├── receta_lab.txt
├── nota_importante.txt
├── calculo_tema3.txt
├── estadistica.datos
├── derecho.resumen
├── arte_historia.txt
├── playlist_favoritos.txt
├── configuracion_red.txt
├── factura_electricidad.txt
├── manual_usuario.txt
└── cronograma_semana.txt
```

## ✅ Resultado esperado

```
laboratorio/
├── matematicas/
│   ├── algebra.parcial
│   ├── calculo_tema3.txt
│   └── estadistica.datos
├── ciencias/
│   ├── termodinamica.tarea
│   └── anatomia.apuntes
├── programacion/
│   ├── programacion.py
│   └── sql.ejercicio
├── humanidades/
│   ├── poetica.ensayo
│   ├── historia_central.txt
│   ├── derecho.resumen
│   └── arte_historia.txt
├── economia/
│   └── economia.resumen
├── personal/
│   ├── foto_laboratorio.png
│   ├── receta_lab.txt
│   ├── playlist_favoritos.txt
│   ├── factura_electricidad.txt
│   └── cronograma_semana.txt
├── sistema/
│   ├── configuracion_red.txt
│   └── manual_usuario.txt
└── nota_importante.txt
```

## 💡 Pistas

1. **Primero averigua dónde estás**: Usa `pwd` para conocer tu ubicación actual y `ls` para ver qué hay en el directorio. No puedes mover archivos si no sabes en qué carpeta estás.

2. **Crea las carpetas antes de mover archivos**: Piensa en qué categorías necesitas. Cada grupo de archivos relacionados necesita su propia carpeta. Usa `mkdir nombre_carpeta` para crear cada una.

3. **Los archivos se mueven con `mv`**: La sintaxis es `mv archivo carpeta_destino/`. Puedes mover varios archivos a la vez si los listas uno tras otro antes de la carpeta destino.

## 🧪 Verificación

```bash
# Verificar que no quedan archivos sueltos (excepto nota_importante.txt)
ls laboratorio/
# Deberías ver solo carpetas + nota_importante.txt

# Verificar el contenido de cada subcarpeta
ls laboratorio/matematicas/
ls laboratorio/ciencias/
ls laboratorio/programacion/
ls laboratorio/humanidades/
ls laboratorio/economia/
ls laboratorio/personal/
ls laboratorio/sistema/

# Contar archivos en cada carpeta
find laboratorio/ -type f | wc -l
# Debería mostrar 20 archivos en total
```

## 🏆 Criterio de finalización

El laboratorio está completo cuando:

- [ ] Existen exactamente 7 subcarpetas dentro de `laboratorio/`
- [ ] Cada archivo está en la subcarpeta que le corresponde
- [ ] `nota_importante.txt` sigue en la raíz de `laboratorio/`
- [ ] No hay archivos sueltos fuera de carpetas (excepto la nota)
- [ ] Cada subcarpeta contiene los archivos correctos según su temática

