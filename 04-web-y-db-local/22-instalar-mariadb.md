# Caso 22 — Tu Primera Base de Datos

Instalas MariaDB en local: servicio, BD, usuario y datos reales.

## Tareas

- [ ] Instalar: `sudo apt install mariadb-server`
- [ ] Activar el servicio: `systemctl enable --now mariadb`
- [ ] Ejecutar `mysql_secure_installation` (root password + quitar anónimos)
- [ ] Entrar con `sudo mariadb`
- [ ] Crear base `tienda`, usuario dedicado con contraseña y `GRANT` de privilegios
- [ ] Importar `db.sql` del proyecto-guiado (`mariadb -u usuario -p tienda < db.sql`)
- [ ] Consultar por terminal: `SHOW TABLES;` y un `SELECT`

## Verificación

```bash
systemctl is-active mariadb
mariadb -u tienda_user -p tienda -e "SHOW TABLES; SELECT COUNT(*) FROM productos;"
```

> Esta BD la consumirán Laravel (caso 24), el LAMP local (23) y tu VPS (31).
