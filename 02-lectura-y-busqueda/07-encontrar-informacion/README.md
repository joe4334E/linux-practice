# 🐧 Caso 07 — Encontrar la Información Importante

## 🎭 Situación
Trabajas como asistente de TI junior en una empresa pequeña. Esta mañana el servidor generó un archivo de registro (log) enorme con cientos de líneas de actividad. Tu gerente necesita saber SOLO sobre errores y advertencias que ocurrieron anoche. No puede revisar todo el archivo manualmente — necesitas buscar la información importante rápidamente.

## 🎯 Misión
Buscar y filtrar información específica dentro de un archivo de registro del servidor. Debes encontrar todas las líneas que contengan errores, advertencias, y patrones específicos como fallos de base de datos o problemas de memoria.

## 📋 Objetivos
- Buscar todas las líneas que contengan una palabra clave específica
- Encontrar todas las entradas de error del sistema
- Encontrar todas las entradas de advertencia
- Buscar patrones específicos como errores de base de datos
- Contar cuántas ocurrencias hay de un tipo específico de evento

## 🚫 Restricciones
- Solo puedes usar la terminal, sin interfaz gráfica
- No está permitido usar editores como `nano`, `vim` ni `gedit`
- No puedes crear scripts ni usar programas que no se hayan enseñado en clase
- No se permite abrir el archivo en un navegador ni procesador de texto

## 📁 Situación inicial
```
datos/
└── servidor_2025.log    (~270 líneas, registro del servidor con INFO, WARNING, ERROR)
```

## ✅ Resultado esperado
1. Puedes encontrar todas las líneas que contienen `[ERROR]` en el archivo
2. Puedes encontrar todas las líneas que contienen `[WARNING]` en el archivo
3. Puedes encontrar errores específicos de base de datos
4. Puedes contar cuántos errores hay en total
5. Puedes encontrar errores que contengan una palabra específica como "autenticación"

## 💡 Pistas
1. Existe un comando diseñado específicamente para buscar texto dentro de archivos. Piensa en "filtrar" o "cribar" el contenido.
2. Puedes usar el comando con comillas para buscar una frase exacta, como `[ERROR]` o `[WARNING]`.
3. Para contar resultados, muchos comandos tienen una opción que muestra solo el número de coincidencias en lugar del texto completo.

## 🧪 Verificación
- Ejecuta `grep "[ERROR]" datos/servidor_2025.log` y verifica que aparecen todas las líneas de error
- Ejecuta `grep "[WARNING]" datos/servidor_2025.log` y verifica que aparecen las advertencias
- Ejecuta `grep -c "[ERROR]" datos/servidor_2025.log` y verifica el número de errores
- Ejecuta `grep "[ERROR].*base de datos" datos/servidor_2025.log` para encontrar errores de base de datos
- Escribe `grep "autenticación" datos/servidor_2025.log` para encontrar problemas de autenticación

## 🏆 Criterio de finalización
El laboratorio está completo cuando el estudiante puede demostrar que puede buscar por diferentes patrones, contar ocurrencias, y explicar qué tipo de información puede extraer de un archivo de log usando búsqueda de texto.

