# 🐧 Caso 11 — Filtrar Información

## 🎭 Situación

Eres analista de datos en prácticas en una empresa de tecnología. Tu supervisor te entrega un archivo de registro de acceso del servidor web y te pide que realices un análisis completo: contar las solicitudes, encontrar las IPs más frecuentes, identificar patrones de error, y crear estadísticas resumidas. Todo debe hacerse desde la terminal, sin herramientas gráficas.

## 🎯 Misión

Analizar un archivo de registros de acceso del servidor para extraer estadísticas útiles: total de solicitudes, IPs más activas, distribución de códigos de estado, y patrones sospechosos de acceso.

## 📋 Objetivos

- Contar el número total de solicitudes en el registro
- Identificar las 5 IPs con más solicitudes
- Encontrar todas las solicitudes con código de estado 403 (prohibido) y 500 (error interno)
- Contar cuántas solicitudes hay por cada método HTTP (GET, POST, PUT, DELETE)
- Identificar las URLs más solicitadas
- Crear un archivo de resumen con todas las estadísticas

## 🚫 Restricciones

- Solo puedes usar la terminal, sin interfaces gráficas
- No está permitido crear scripts (`.sh`, `.py`, etc.)
- Solo puedes usar comandos vistos en clase: `grep`, `sort`, `uniq`, `wc`, `head`, `tail`, `cat`, y operadores de redirección `>` y `>>`
- No puedes instalar software adicional

## 📁 Situación inicial

```
11-filtrar-registros/
└── logs/
    └── acceso_servidor.log
```

## ✅ Resultado esperado

Al finalizar deberías haber:

1. **Contado** el total de solicitudes en el archivo
2. **Identificado** las 5 IPs más frecuentes con sus conteos
3. **Extraído** las líneas con errores 403 y 500
4. **Contado** las solicitudes por método HTTP
5. **Encontrado** las URLs más solicitadas
6. **Generado** un archivo `estadisticas.txt` con un resumen completo

## 💡 Pistas

1. Para contar solicitudes usa `wc -l` sobre el archivo. Para extraer solo las IPs (la primera columna de cada línea), usa `grep` o piensa en qué parte de la línea siempre aparece al inicio.

2. Para ordenar y contar ocurrencias, combina `sort` con `uniq -c`. Por ejemplo: `... | sort | uniq -c | sort -rn` te dará las ocurrencias ordenadas de mayor a menor.

3. Los códigos de estado aparecen al final de cada línea. Puedes usar `grep` con el patrón directo (por ejemplo, buscar " 403" o " 500") para filtrar por código de respuesta.

## 🧪 Verificación

```bash
# Contar total de solicitudes
wc -l logs/acceso_servidor.log

# Verificar las 5 IPs más comunes
grep -oE '^[0-9]+\.[0-9]+\.[0-9]+\.[0-9]+' logs/acceso_servidor.log | sort | uniq -c | sort -rn | head -5

# Contar errores 403
grep -c " 403$" logs/acceso_servidor.log

# Contar errores 500
grep -c " 500$" logs/acceso_servidor.log

# Verificar que el archivo de estadísticas existe
cat estadisticas.txt
```

## 🏆 Criterio de finalización

El laboratorio está completo cuando:

- [ ] Se contó correctamente el total de solicitudes
- [ ] Se identificaron las 5 IPs más frecuentes con sus conteos
- [ ] Se extrajeron las solicitudes con error 403 y 500
- [ ] Se contaron las solicitudes por cada método HTTP
- [ ] Se generó el archivo `estadisticas.txt` con el resumen
- [ ] Se usaron al menos 3 pipes `|` en las operaciones

