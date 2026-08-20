# 🐧 Caso 09 — Registros del Sistema

## 🎭 Situación

Recién contratado como administrador junior en una empresa pequeña, te asignaron acceso a los registros del servidor principal. El equipo de seguridad sospecha que hay intentos de acceso no autorizados y que la aplicación web está presentando errores recurrentes. Tu jefe te pide que revises los logs, identifiques los patrones problemáticos y guardes los hallazgos en archivos separados para que el equipo de análisis pueda revisarlos por la tarde.

## 🎯 Misión

Investigar los registros de autenticación y de la aplicación web para identificar intentos de login fallidos, extraer patrones de errores, y organizar la información encontrada en archivos independientes que sirvan como insumo para un reporte de seguridad.

## 📋 Objetivos

- Buscar y contar todos los intentos de login fallidos en el registro de autenticación
- Identificar los usuarios e IPs más frecuentes en los intentos fallidos
- Encontrar todos los registros de error (ERROR) en el log de la aplicación
- Extraer las advertencias (WARNING) del log de la aplicación
- Guardar los resultados de cada búsqueda en archivos separados usando redirección
- Comparar el contenido de dos archivos generados

## 🚫 Restricciones

- Solo puedes usar la terminal, sin interfaces gráficas
- No está permitido crear scripts (`.sh`, `.py`, etc.)
- Solo puedes usar comandos vistos en clase: `grep`, `cat`, `head`, `tail`, `less`, `wc`, y operadores de redirección `>` y `>>`
- No puedes instalar software adicional

## 📁 Situación inicial

```
09-registros/
└── logs/
    ├── auth.log
    └── aplicacion.log
```

## ✅ Resultado esperado

Al finalizar deberías haber:

1. **Contado** el total de intentos fallidos de login
2. **Identificado** los 3 usuarios más atacados y las IPs más frecuentes
3. **Generado** un archivo `fallidos_auth.txt` con solo las líneas de login fallido
4. **Generado** un archivo `errores_app.txt` con las líneas de error de la aplicación
5. **Generado** un archivo `advertencias_app.txt` con las advertencias de la aplicación
6. **Generado** un archivo `resumen.txt` que combine un resumen de los hallazgos
7. **Usado** pipes (`|`) para encadenar operaciones de búsqueda y filtrado

## 💡 Pistas

1. Para buscar solo las líneas que contengan "fallido" en auth.log, piensa en qué comando permite filtrar líneas por un patrón de texto. Combinalo con `wc -l` para contarlas.

2. Para separar errores de advertencias de la aplicación, recuerda que puedes usar `>` para crear un archivo nuevo con el resultado de una búsqueda. Los niveles de log aparecen entre corchetes: `[ERROR]` y `[WARNING]`.

3. Si necesitas combinar resultados de distintas búsquedas en un solo archivo, puedes usar `>>` para agregar contenido al final de un archivo existente sin sobreescribirlo.

## 🧪 Verificación

```bash
# Verificar que los archivos de salida existen
ls -la fallidos_auth.txt errores_app.txt advertencias_app.txt

# Contar líneas de cada archivo generado
wc -l fallidos_auth.txt errores_app.txt advertencias_app.txt

# Verificar que fallidos_auth.txt solo contiene "fallido"
grep -c "fallido" fallidos_auth.txt

# Verificar que errores_app.txt solo contiene "[ERROR]"
grep -c "\[ERROR\]" errores_app.txt

# Verificar que advertencias_app.txt solo contiene "[WARNING]"
grep -c "\[WARNING\]" advertencias_app.txt
```

## 🏆 Criterio de finalización

El laboratorio está completo cuando:

- [ ] Se generaron los 4 archivos de salida con la información correcta
- [ ] `fallidos_auth.txt` contiene exactamente los registros de login fallido
- [ ] `errores_app.txt` contiene solo los registros con nivel `[ERROR]`
- [ ] `advertencias_app.txt` contiene solo los registros con nivel `[WARNING]`
- [ ] Se usaron al menos 3 pipes o redirecciones diferentes
- [ ] Los conteos son correctos (se verifican con `wc -l`)

