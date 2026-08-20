# 🐧 Caso 10 — Generar un Reporte

## 🎭 Situación

Trabajas en una tienda de tecnología pequeña. El dueño te entrega unos archivos con datos de ventas crudas del mes de noviembre, el inventario actual y una lista de tareas pendientes. Necesita que organices todo en reportes claros: uno con las ventas de alto valor, otro con un resumen mensual, y un reporte final que combine toda la información relevante. Todo debe quedar guardado en archivos que pueda imprimir y revisar.

## 🎯 Misión

Procesar los datos de ventas, inventario y tareas pendientes para generar reportes organizados en archivos separados usando redirección de salida.

## 📋 Objetivos

- Crear un archivo con las ventas cuyo total supere cierto monto (ventas de alto valor)
- Generar un resumen mensual con estadísticas clave del archivo de ventas
- Crear un archivo consolidado que combine información de inventario y tareas pendientes
- Practicar el uso de `>` para crear archivos nuevos y `>>` para agregar contenido

## 🚫 Restricciones

- Solo puedes usar la terminal, sin interfaces gráficas
- No está permitido crear scripts (`.sh`, `.py`, etc.)
- Solo puedes usar comandos vistos en clase: `cat`, `head`, `tail`, `less`, `grep`, `wc`, `sort`, y operadores `>` y `>>`
- No puedes instalar software adicional

## 📁 Situación inicial

```
10-generar-reporte/
└── datos/
    ├── ventas_noviembre.csv
    ├── inventario.txt
    └── tareas_pendientes.txt
```

## ✅ Resultado esperado

Al finalizar deberías haber:

1. **Archivo `ventas_altas.txt`** con solo las ventas cuyo total sea mayor a $500
2. **Archivo `resumen_mensual.txt`** con información resumida del mes (total de ventas, cantidades, etc.)
3. **Archivo `consolidado.txt`** que combine datos del inventario y las tareas pendientes
4. **Haber practicado** al menos 5 usos diferentes de `>` y `>>`

## 💡 Pistas

1. Para filtrar solo las ventas con Total mayor a 500, necesitas buscar en la columna de Total. Piensa en cómo puedes usar `grep` con un patrón numérico o cómo extraer las líneas que contengan montos altos. Luego redirige el resultado a un archivo con `>`.

2. Para el resumen mensual, puedes empezar creando el archivo con `>` y luego ir agregando información con `>>`. Por ejemplo: primero escribes un título, luego agregas el conteo de ventas, luego los totales, etc.

3. Para el consolidado, puedes combinar el contenido de los dos archivos con `cat inventario.txt tareas_pendientes.txt > consolidado.txt`, o puedes ir escribiendo secciones una por una usando `>>`.

## 🧪 Verificación

```bash
# Verificar que los archivos de reporte existen
ls -la ventas_altas.txt resumen_mensual.txt consolidado.txt

# Verificar ventas_altas.txt contiene solo montos altos
grep -E "([5-9][0-9]{2}\.[0-9]{2}|[0-9]{4}\.[0-9]{2})" ventas_altas.txt | wc -l

# Verificar resumen_mensual.txt tiene contenido
wc -l resumen_mensual.txt

# Verificar consolidado.txt combina información
wc -l consolidado.txt
```

## 🏆 Criterio de finalización

El laboratorio está completo cuando:

- [ ] Se generaron los 3 archivos de reporte
- [ ] `ventas_altas.txt` contiene solo ventas con total > $500
- [ ] `resumen_mensual.txt` incluye al menos 3 estadísticas del mes
- [ ] `consolidado.txt` combina información de inventario y tareas
- [ ] Se usaron al menos 3 redirecciones `>` o `>>` diferentes
- [ ] Los archivos tienen formato legible (no solo datos crudos mezclados)

