# 🐧 Linux — Sistemas Operativos

> De la terminal básica a tu propia pyme digital en producción. Todo por CLI, estilo "configuro mi máquina desde cero".

## Descripción

Curso práctico orientado a desarrollo real: configuras tu máquina como herramienta de trabajo (kitty, tmux, bash/zsh, dotfiles), instalas lenguajes y frameworks por consola (Laravel, MERN), automatizas con bash y cron, publicas en la nube, levantas tu VPS con HTTPS — y cierras automatizando todo con un installer TUI propio y un proyecto final completo.

## Progresión completa

| Módulo | Casos | Resultado verificable |
|--------|-------|----------------------|
| `00-prerrequisito/` | 1–12 | Autoevaluación de terminal básica |
| `01-mi-terminal/` | 13–15 | kitty+tmux config, .bashrc propio, repo de dotfiles |
| `02-lenguajes-dev/` | 16–17 | Python/Node/PHP/C/Rust por CLI + git real |
| `03-shell-scripting/` | E1–E20 | 20 ejercicios bash→zsh→cron + scripts propios en ~/bin |
| `04-web-y-db-local/` | 22–23 | Tu primera BD (MariaDB) + LAMP en localhost |
| `05-frameworks/` | 24–26 | Laravel + React/Vite + MongoDB/MERN funcionando |
| `06-cloud-deploy/` | 27–29 | URLs vivas: Pages, Vercel, S3 |
| `07-vps-produccion/` | 30–33 | VPS real: SSH, LAMP, Docker, HTTPS |
| `08-installer-tui/` | 34 | Installer TUI propio con perfiles por rama (fullstack-php, mern-stack, rust-dev, python-data…) |
| `09-pyme-final/` | 35 | Pyme digital completa desplegada — proyecto final con rúbrica |

## Cómo usar

```bash
git clone <URL-del-repo>
cd linux-practice
cat 01-mi-terminal/13-kitty-y-tmux.md    # tareas → verifica → siguiente archivo
```

Cada caso es un `.md` directo: **tareas numeradas + verificación**. Sin teoría larga.

## Requisitos

- Linux nativo, VM o **WSL2 con WSLg** (Windows 11) — necesario para kitty
- Cuentas gratuitas: GitHub, Vercel, AWS Free Tier
- Un VPS free tier (EC2 u Oracle Free) para los módulos 07–09
- Los casos básicos se resuelven sin scripts; scripting llega cuando toca (módulo 03)

## Estructura

```
├── 00-prerrequisito/       # casos 1–12 (autoestudio)
├── proyecto-guiado/        # repo común que se clona y despliega
├── 01-mi-terminal/         # kitty/tmux, bashrc, dotfiles (13–15)
├── 02-lenguajes-dev/       # lenguajes CLI + git (16–17)
├── 03-shell-scripting/     # 20 ejercicios bash/zsh/cron (18–21) + dotfiles-base/
├── 04-web-y-db-local/      # MariaDB + LAMP local (22–23)
├── 05-frameworks/          # Laravel, React/Vite, MongoDB-MERN (24–26)
├── 06-cloud-deploy/        # Pages, Vercel, S3 (27–29)
├── 07-vps-produccion/      # VPS, LAMP, Docker, HTTPS (30–33)
├── 08-installer-tui/       # installer con perfiles por rama (34)
├── 09-pyme-final/          # proyecto final con rúbrica (35)
└── .docente/               # guías del instructor (no compartir)
```

## Licencia

MIT
