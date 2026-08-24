# Caso 20 — Tu Entorno: bash, zsh y Dotfiles (Ejercicios 13–17)

Personalizas tu shell sobre las configs base del curso (`dotfiles-base/`).

## Ejercicio 13 — Cargar la base

- [ ] Copia `dotfiles-base/.bashrc.base` a tu `$HOME` como `.bashrc` (respalda el tuyo antes)
- [ ] `source ~/.bashrc`; revisa qué aliases/funciones trae
- [ ] Agrega 3 aliases propios al final

## Ejercicio 14 — ~/bin en PATH

- [ ] Crea `~/bin`, agrégalo al PATH en `.bashrc`
- [ ] Mueve ahí tus scripts de los casos 18–19 y correlos como comandos (`backup.sh` desde cualquier lado)

## Ejercicio 15 — PS1 personalizado

- [ ] Prompt con colores y directorio actual
- [ ] Bonus: mostrar la rama git actual

## Ejercicio 16 — Migrar a zsh + oh-my-zsh

- [ ] Instala zsh y oh-my-zsh
- [ ] Usa `dotfiles-base/.zshrc.base` como punto de partida
- [ ] Migra tus aliases y funciones; anota 3 diferencias bash vs zsh
- [ ] Deja zsh como shell por defecto (`chsh`) si te convence

## Ejercicio 17 — Atajos de poder

- [ ] Domina: Ctrl+R (buscar en historial), `!!`, `!$`, Ctrl+C, Ctrl+L
- [ ] Configura `HISTSIZE`/`HISTFILESIZE` en tu rc

## Verificación

```bash
echo $SHELL          # zsh si migraste
alias                # tus aliases activos
backup.sh --help     # corre desde ~/bin sin ruta completa
```
