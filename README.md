# 🐧 Linux — Sistemas Operativos

> Colección de laboratorios prácticos basados en casos de estudio para la materia de Sistemas Operativos

---

## Descripción

Este repositorio reúne una serie de laboratorios diseñados para que los estudiantes aprendan Linux de forma **práctica, contextualizada y autónoma**. Cada carpeta contiene un escenario real (un problema que resolver) en lugar de una lista de comandos para memorizar.

No se busca que repitas instrucciones: se busca que **descubras los comandos que necesitas** para resolver cada caso. Esa es la diferencia entre memorizar y aprender.

## Objetivo

Al completar los 12 laboratorios, el estudiante será capaz de:

- Navegar el sistema de archivos con absolute y relative paths
- Crear, copiar, mover, renombrar y eliminar archivos y directorios
- Leer, buscar y filtrar contenido de archivos
- Utilizar redirecciones de entrada y salida
- Combinar comandos con pipes para tareas complejas

## Cómo usar

```bash
# 1. Clona el repositorio
git clone https://github.com/usuario/linux-sistemas-operativos.git

# 2. Navega al laboratorio que quieras
cd linux-sistemas-operativos/01-navegacion

# 3. Lee el README del laboratorio
cat README.md

# 4. Resuelve el caso usando solo la terminal
```

Cada laboratorio contiene:
- `README.md` — Enunciado del caso, misión, pistas y criterios de finalización
- `laboratorio/` (o carpeta de datos) — Archivos y directorios de trabajo para el escenario

## Requisitos

- Una terminal Linux (sin interfaz gráfica)
- Ganas de resolver problemas
- No se permiten scripts: el objetivo es **aprender los comandos manualmente**

## Entorno de trabajo

### 🐧 Linux nativo (recomendado)

Cualquier distribución funciona, pero se recomienda:

- **Ubuntu 22.04+** o **Linux Mint** — ideal para principiantes
- **Debian** — estable y ligero

Si ya tienes Linux instalado, ¡estás listo!

### 🪟 Windows con WSL2

1. Abre PowerShell como administrador:
   ```powershell
   wsl --install -d Ubuntu
   ```
2. Reinicia el equipo cuando se te pida
3. Abre **Ubuntu** desde el menú Inicio
4. Configura tu usuario y contraseña en la primera ejecución

> WSL2 te da un terminal Linux real dentro de Windows. Es la forma más fácil de practicar sin instalar otro sistema.

### 🖥️ Máquina virtual

Si prefieres un entorno aislado:

1. Descarga [VirtualBox](https://www.virtualbox.org/) o [VMware](https://www.vmware.com/)
2. Crea una VM con Ubuntu Server o Ubuntu Desktop
3. Asigna al menos 2 GB de RAM y 20 GB de disco
4. Usa la terminal de la VM para trabajar

## Progresión de dificultad

| Nivel | Laboratorios | Temas |
|-------|-------------|-------|
| 🟢 Básico | 01 — 05 | Navegación, archivos, directorios, creación, copia, movimiento, eliminación |
| 🟡 Intermedio | 06 — 09 | Lectura de archivos, búsqueda con `find`/`grep`, filtros |
| 🟠 Avanzado | 10 — 12 | Pipes, redirección, combinación de comandos, tareas complejas |

## Estructura del repositorio

```
linux-sistemas-operativos/
├── README.md
├── 01-fundamentos/
│   ├── 01-laboratorio-desordenado/
│   │   ├── README.md
│   │   └── laboratorio/
│   ├── 02-proyecto-desaparecido/
│   │   ├── README.md
│   │   └── proyecto/
│   ├── 03-descargas-desordenadas/
│   │   ├── README.md
│   │   └── descargas/
│   ├── 04-copia-de-seguridad/
│   │   ├── README.md
│   │   └── proyecto/
│   └── 05-material-desordenado/
│       ├── README.md
│       └── material/
├── 02-lectura-y-busqueda/
│   ├── 06-que-dice-el-archivo/
│   │   ├── README.md
│   │   └── archivos/
│   ├── 07-encontrar-informacion/
│   │   ├── README.md
│   │   └── datos/
│   ├── 08-buscar-archivos/
│   │   ├── README.md
│   │   └── laboratorio/
│   └── 09-registros/
│       ├── README.md
│       └── logs/
├── 03-redireccion-y-pipes/
│   ├── 10-generar-reporte/
│   │   ├── README.md
│   │   └── datos/
│   ├── 11-filtrar-registros/
│   │   ├── README.md
│   │   └── logs/
│   └── 12-desafio-pipes/
│       ├── README.md
│       └── datos/
└── 04-retos/
    ├── README.md
    └── bandit/
        ├── README.md
        └── bandit-desde-0.md
```

## Licencia

Este proyecto está bajo la licencia [MIT](LICENSE).

---

*Hecho con terminal y paciencia para la materia de Sistemas Operativos.*
