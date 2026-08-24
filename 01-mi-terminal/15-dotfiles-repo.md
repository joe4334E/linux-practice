# Caso 15 — Repo de Dotfiles

Todo dev real versiona su configuración. Tus configs de kitty, tmux y bash van a un repo público.

## Tareas

- [ ] Crear repo público `dotfiles` en tu GitHub
- [ ] Organizar: `dotfiles/kitty/`, `dotfiles/tmux/`, `dotfiles/bash/`
- [ ] Escribir `install.sh` que copie o linke (symlink) cada config a su lugar
- [ ] Clonar tu repo y correr `install.sh` para restaurar todo
- [ ] Push y compartir la URL

## Verificación

```bash
ls ~/dotfiles/
bash ~/dotfiles/install.sh   # restaura tus configs sin errores
git -C ~/dotfiles log --oneline
```
