# 🎯 Bandit — OverTheWire

Bandit es un wargame diseñado para principiantes en seguridad y Linux. Consiste en una serie de niveles a los que accedes por **SSH**. En cada nivel debes encontrar una contraseña oculta que te da acceso al siguiente.

---

## Conexión

```bash
ssh bandit0@bandit.labs.overthewire.org -p 2220
```

| Campo | Valor |
|-------|-------|
| Host | `bandit.labs.overthewire.org` |
| Puerto | `2220` |
| Usuario nivel 0 | `bandit0` |
| Contraseña nivel 0 | `bandit0` |

> La contraseña de cada nivel es la contraseña para el SSH del siguiente nivel.

## Walkthrough — Niveles 0 a 5

### Nivel 0 → Nivel 1
**Enunciado:** La contraseña está guardada en un archivo llamado `readme` en el directorio home.

**Comando clave:**
```bash
cat readme
```

**Qué aprendes:** Leer el contenido de un archivo con `cat`.

---

### Nivel 1 → Nivel 2
**Enunciado:** La contraseña está en un archivo llamado `-` (guión).

**Comando clave:**
```bash
cat ./-
```

**Qué aprendes:** Los archivos con nombres especiales (como `-`) se tratan como argumentos. Usa `./` para forzar que se interprete como ruta.

---

### Nivel 2 → Nivel 3
**Enunciado:** La contraseña está en un archivo con espacios en el nombre.

**Comando clave:**
```bash
cat "spaces in this filename"
```

**Qué aprendes:** Las comillas dobles permiten manejar nombres con espacios.

---

### Nivel 3 → Nivel 4
**Enunciado:** La contraseña está oculta en un archivo oculto dentro del directorio `inhere`.

**Comando clave:**
```bash
cd inhere
ls -la
cat .hidden
```

**Qué aprendes:** Los archivos ocultos empiezan con `.`. Usa `ls -a` para verlos.

---

### Nivel 4 → Nivel 5
**Enunciado:** La contraseña está en uno de los archivos dentro de `inhere/`. Solo uno es legible.

**Comando clave:**
```bash
cd inhere
for f in *; do file "$f"; done
cat ./-file07
```

**Qué aprendes:** `file` identifica el tipo de un archivo. No todo lo que parece texto es texto.

---

### Nivel 5 → Nivel 6
**Enunciado:** La contraseña está en un archivo que:
- tiene tamaño de **33 bytes**
- es **legible por el usuario**
- está en algún lugar dentro de `/home/bandit0/go frogs`

**Comando clave:**
```bash
find / -size 33c -readable 2>/dev/null
```

**Qué aprendes:** `find` con filtros de tamaño y permisos. Redirige errores a `/dev/null`.

## Comandos útiles para Bandit

| Comando | Uso |
|---------|-----|
| `ls -la` | Listar archivos, incluyendo ocultos y permisos |
| `cat` | Mostrar contenido de un archivo |
| `file` | Identificar tipo de archivo |
| `du -h` | Ver tamaño de archivos |
| `find` | Buscar archivos por nombre, tamaño, permisos |
| `strings` | Extraer texto legible de archivos binarios |
| `base64 -d` | Decodificar texto en Base64 |
| `grep` | Buscar patrones dentro de archivos |
| `file` | Detectar si un archivo es binario o texto |

## Tips

1. **Si no sabes qué hacer**, explora: `ls`, `ls -la`, `file *`, `find`
2. **Lee las pistas** del enunciado con atención: suelen decirte exactamente qué buscar
3. **No te frustres**: algunos niveles requieren probar varias cosas antes de acertar
4. **Documentación en terminal**: usa `man comando` o `comando --help`
5. **Detrás de cada nivel hay un concepto**: no solo busques la contraseña, entierra *qué* estás aprendiendo

## Después del nivel 5

Bandit tiene **34 niveles** (0–33 + un nivel final). A partir del nivel 6 se vuelven más interesantes: aprenderás sobre permisos avanzados, archivos con espacios en nombres, grep con expresiones regulares, decodificación, compresión y más.

Si llegas al nivel 10, ya tienes un nivel de Linux por encima del promedio de la mayoría de desarrolladores.

**No pares en el 5.**

---

> *"The quieter you become, the more you can hear." — Ram Dass*
