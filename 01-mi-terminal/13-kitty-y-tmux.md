# Caso 13 — Kitty y tmux

Tu terminal de trabajo para todo el curso. Configs se editan con `nano`.

## Tareas — Kitty

- [ ] Instalar kitty (`sudo apt install kitty`)
- [ ] Instalar una Nerd Font (ej. JetBrainsMono Nerd Font)
- [ ] Crear `~/.config/kitty/kitty.conf`
- [ ] Configurar: fuente, tamaño, opacidad de fondo
- [ ] Dejar kitty como tu terminal por defecto

## Tareas — tmux

- [ ] Instalar tmux
- [ ] Dominar: sesiones, windows, splits verticales/horizontales, detach/attach
- [ ] Crear `~/.tmux.conf`: prefijo C-a, mouse on, splits con `|` y `-`
- [ ] Recargar la config sin cerrar la sesión

## Verificación

```bash
kitty --version && tmux -V
tmux ls    # sesión viva después de cerrar y reabrir kitty
```

> Requisito: entorno gráfico (Linux nativo, VM o WSL2 con WSLg en Windows 11).
