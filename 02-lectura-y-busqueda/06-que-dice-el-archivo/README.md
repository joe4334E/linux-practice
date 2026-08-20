# 🐧 Caso 06 — ¿Qué Dice Este Archivo?

## 🎭 Situación
Encontraste una carpeta compartida en el servidor de la universidad con varios archivos de texto. Parecen documentos que alguien dejó guardados hace tiempo: uno parece una historia misteriosa, otro tiene datos meteorológicos, otro una canción y otro un artículo científico. Necesitas revisarlos rápidamente para decidir cuáles son útiles y cuáles se pueden eliminar.

## 🎯 Misión
Examinar cuatro archivos de texto diferentes para conocer su contenido sin abrirlos en un editor gráfico. Debes poder ver el contenido completo, solo las primeras líneas, solo las últimas líneas, y navegar por archivos largos línea por línea.

## 📋 Objetivos
- Mostrar el contenido completo de un archivo en la terminal
- Leer únicamente las primeras líneas de un archivo
- Leer únicamente las últimas líneas de un archivo
- Navegar por un archivo largo de forma interactiva (avanzar, retroceder, salir)

## 🚫 Restricciones
- Solo puedes usar la terminal, sin interfaz gráfica
- No está permitido usar editores como `nano`, `vim` ni `gedit`
- No puedes crear scripts ni usar programas que no se hayan enseñado en clase
- No se permite usar `cat` combinado con otros comandos usando pipes

## 📁 Situación inicial
```
archivos/
├── archivo_misterioso.txt    (~120 líneas, historia de ficción)
├── datos_clima.txt           (~160 líneas, tabla de datos meteorológicos)
├── cancion_folklorica.txt    (~60 líneas, poema/canción)
└── articulo_cientifico.txt   (~110 líneas, artículo académico)
```

## ✅ Resultado esperado
1. Puedes ver el contenido completo de `cancion_folklorica.txt` sin necesidad de desplazarte
2. Puedes ver solo las primeras 5 líneas de `datos_clima.txt` para leer el encabezado
3. Puedes ver solo las últimas 10 líneas de `archivo_misterioso.txt` para ver el final de la historia
4. Puedes abrir `articulo_cientifico.txt` en un visor interactivo, desplazarte con las flechas o teclas de espacio, y salir presionando `q`

## 💡 Pistas
1. Para ver todo el contenido de un archivo en pantalla, existe un comando que lo imprime directamente. Piensa en cómo "imprimir" un archivo.
2. Para ver solo el inicio o el final, hay comandos que aceptan un número de líneas como parámetro. Uno de ellos tiene que ver con la cabeza y el otro con la cola.
3. Para navegar por un archivo largo sin saturar la pantalla, hay un comando que muestra el contenido de forma paginada. Para salir, presiona la tecla que inicia "quit".

## 🧪 Verificación
- Ejecuta `cat archivos/cancion_folklorica.txt` y verifica que se muestra todo el poema
- Ejecuta `head -5 archivos/datos_clima.txt` y verifica que aparecen solo 5 líneas incluyendo el encabezado
- Ejecuta `tail -10 archivos/archivo_misterioso.txt` y verifica que aparecen las últimas 10 líneas
- Ejecuta `less archivos/articulo_cientifico.txt`, desplázate y presiona `q` para salir
- Verifica que `head` y `tail` aceptan números diferentes de líneas

## 🏆 Criterio de finalización
El laboratorio está completo cuando el estudiante puede demostrar las cuatro operaciones (ver completo, ver inicio, ver final, navegar interactivamente) y explica en qué situaciones usaría cada una.

